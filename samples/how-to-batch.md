---
layout: default
title: Run a batch of prompts
---

# Run a batch of prompts

Use this guide when you have a list of prompts in a text file and want every result saved to one file.

**Before you start:** the mock server is running and `HAMFEST_API_KEY` is set. If not, follow the [quick-start](quickstart.html) first.

## Steps

1. In the `samples/api` folder, create `prompts.txt` with one prompt per line. Blank lines are skipped.

   ```text
   Summarize this ticket
   Translate hello to French
   ```

2. Run the batch script:

   ```bash
   python3 batch_prompts.py
   ```

   ```text
   ok    Summarize this ticket
   ok    Translate hello to French
   Saved 2 results to results.jsonl
   ```

3. Open `results.jsonl`. Each line is one complete API response:

   ```json
   {"id": "cmpl_4a4f1bdf97b7", "model": "hamfest-small-1", "output": "Echo: Summarize this ticket", "usage": {"prompt_tokens": 3, "output_tokens": 4}}
   ```

## Change the defaults

| To… | Do this |
|---|---|
| Use the larger model | In `batch_prompts.py`, set `MODEL = "hamfest-large-1"` |
| Allow longer outputs | Change `"max_tokens": 32` to any value from 1 to 512 |
| Call a server other than localhost | `export HAMFEST_API_URL=https://your-host` |

## If a prompt fails

A failed request doesn't stop the batch. The script prints `fail` next to that prompt and writes the error into `results.jsonl` in its place:

```json
{"prompt": "Summarize this ticket", "error": {"code": "unauthorized", "message": "Missing or invalid API key."}}
```

Look up the `code` in the [error table](reference.html#errors).
