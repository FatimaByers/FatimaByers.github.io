"""Send every line of prompts.txt to the Hamfest API and save the results."""
import json
import os
import urllib.error
import urllib.request

API_URL = os.environ.get("HAMFEST_API_URL", "http://localhost:8080")
API_KEY = os.environ["HAMFEST_API_KEY"]
MODEL = "hamfest-small-1"

with open("prompts.txt", encoding="utf-8") as f:
    prompts = [line.strip() for line in f if line.strip()]

with open("results.jsonl", "w", encoding="utf-8") as out:
    for prompt in prompts:
        body = json.dumps({"model": MODEL, "prompt": prompt, "max_tokens": 32}).encode()
        req = urllib.request.Request(
            f"{API_URL}/v1/completions",
            data=body,
            headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req) as resp:
                result = json.load(resp)
        except urllib.error.HTTPError as err:
            result = {"prompt": prompt, "error": json.load(err)["error"]}
        out.write(json.dumps(result) + "\n")
        print("ok   " if "error" not in result else "fail ", prompt)

print(f"Saved {len(prompts)} results to results.jsonl")
