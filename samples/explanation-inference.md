---
layout: default
title: What happens when you call a model
---

# What happens when you call a model

*Inference* is the work a trained model does when it answers a request. Training builds the model once, slowly, on huge amounts of data. Inference runs it again on every request, and it has to be fast. Hamfest exists to do that second job well.

## Why it runs on GPUs

A language model is mostly large tables of numbers. Producing each token means multiplying your input through those tables, billions of times over. A GPU does thousands of these small calculations at the same moment, which is why the same model answers in seconds on a GPU and minutes on a CPU. That's also why each Hamfest model lists a `gpu`: a bigger model needs a GPU with more memory to hold it.

## What a token is

Models don't read words; they read *tokens*, pieces of text that are often a word or part of one. Tokens matter to you for three reasons:

- **Cost.** Usage is counted in tokens, which is why every response includes `usage`.
- **Limits.** A model can only read so much at once. That's its `context_window`.
- **Length.** `max_tokens` caps how much the model writes back, so a runaway answer can't cost more than you expected.

*(To keep things predictable, the mock counts one word as one token. Real tokenizers split text differently.)*

## Small model or large model?

| | `hamfest-small-1` | `hamfest-large-1` |
|---|---|---|
| Context window | 4,096 tokens | 32,768 tokens |
| Runs on | L4 | H100 |
| Good for | Short, high-volume tasks: tagging, short summaries | Long documents and harder reasoning |

Larger models are usually more capable but slower and more expensive per token. Start small, and move up only when the output isn't good enough.

## Latency and throughput

Two numbers describe inference speed, and they pull against each other:

- **Latency** is how long one request takes. It matters most when a person is waiting.
- **Throughput** is how many requests the system finishes per second. It matters most for batch jobs, like the one in [Run a batch of prompts](how-to-batch.html).

Servers raise throughput by grouping requests together on the GPU, which can add a little latency to each one. Knowing which number your application cares about tells you which model and settings to choose.
