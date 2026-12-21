---
layout: default
title: "Quick-start: your first completion"
---

# Quick-start: your first completion

In this tutorial you'll start the Hamfest mock server, list the available models, and send your first prompt. It takes about five minutes.

**You need:** Python 3.8 or later, and a terminal. Nothing else to install.

## 1. Get the code

```bash
git clone https://github.com/{{ site.github_user }}/{{ site.github_user }}.github.io.git
cd {{ site.github_user }}.github.io/samples/api
```

## 2. Start the server

```bash
python3 mock_server.py
```

You should see:

```text
Hamfest mock API running at http://localhost:8080  (Ctrl+C to stop)
```

Leave this terminal open. Open a second terminal for the next steps.

## 3. Save your API key

The mock accepts one key, `hamfest_demo_key`. Store it in an environment variable so you don't paste it into every command:

```bash
export HAMFEST_API_KEY=hamfest_demo_key
```

## 4. List the models

```bash
curl -s http://localhost:8080/v1/models \
  -H "Authorization: Bearer $HAMFEST_API_KEY"
```

```json
{
  "data": [
    { "id": "hamfest-small-1", "context_window": 4096, "gpu": "L4" },
    { "id": "hamfest-large-1", "context_window": 32768, "gpu": "H100" }
  ]
}
```

## 5. Send a prompt

```bash
curl -s -X POST http://localhost:8080/v1/completions \
  -H "Authorization: Bearer $HAMFEST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "hamfest-small-1", "prompt": "Write a haiku about GPUs", "max_tokens": 3}'
```

```json
{
  "id": "cmpl_d66e779f4785",
  "model": "hamfest-small-1",
  "output": "Echo: Write a",
  "usage": { "prompt_tokens": 5, "output_tokens": 3 }
}
```

The mock model echoes your prompt instead of generating text, so you can predict its output. Notice that the output stopped after three tokens: that's `max_tokens` at work.

## You did it

You started a server, authenticated, and got a completion back.

**Next:** [Run a batch of prompts](how-to-batch.html) from a file, or look up every field in the [API reference](reference.html).
