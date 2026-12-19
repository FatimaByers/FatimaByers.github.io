---
layout: default
title: Writing sample — Lanternfish Inference API
---

# Writing sample: Lanternfish Inference API

Lanternfish is a fictional GPU inference API. I built a small working mock of it so every step on these pages can be run and checked, not just read. The mock, its OpenAPI description, and a sample script are in the [`samples/api`](https://github.com/{{ site.github_user }}/{{ site.github_user }}.github.io/tree/main/samples/api) folder.

The set follows the four documentation types, and each page does one job:

| Page | Type | The reader wants to… |
|---|---|---|
| [Quick-start: your first completion](quickstart.html) | Tutorial | Get a working result in about five minutes |
| [Run a batch of prompts](how-to-batch.html) | How-to guide | Finish a specific task they already understand |
| [API reference](reference.html) | Reference | Look up an exact endpoint, field, or error |
| [What happens when you call a model](explanation-inference.html) | Explanation | Understand why the API behaves the way it does |

**How I verified it:** I ran every command and script on these pages against the mock server and copied the responses from real output. The reference matches `openapi.yaml` and `mock_server.py`; if the code changes, the reference changes in the same pull request.
