---
layout: default
title: API reference
---

# API reference

Base URL: `http://localhost:8080` · Format: JSON · Source of truth: [`openapi.yaml`](https://github.com/{{ site.github_user }}/{{ site.github_user }}.github.io/blob/main/samples/api/openapi.yaml)

## Authentication

Send your key in the `Authorization` header on every request:

```text
Authorization: Bearer hamfest_demo_key
```

A missing or wrong key returns `401 unauthorized`.


## List models

`GET /v1/models`

Returns every model you can call.

**Response `200`**

| Field | Type | Description |
|---|---|---|
| `data[].id` | string | The model ID to pass as `model`. |
| `data[].context_window` | integer | Maximum tokens the model can read in one request. |
| `data[].gpu` | string | GPU class the model runs on. |


## Create a completion

`POST /v1/completions`

Sends a prompt to a model and returns its output.

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | Yes | A model ID from [List models](#list-models). |
| `prompt` | string | Yes | The text to send. Can't be empty. |
| `max_tokens` | integer | No | Most tokens to return, from 1 to 512. Default: `64`. |

**Response `200`**

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique ID for this completion, starting with `cmpl_`. |
| `model` | string | The model that produced the output. |
| `output` | string | The generated text. |
| `usage.prompt_tokens` | integer | Tokens in your prompt. |
| `usage.output_tokens` | integer | Tokens in `output`. Never more than `max_tokens`. |


## Errors

Every error has the same shape:

```json
{ "error": { "code": "model_not_found", "message": "Model 'hamfest-huge' does not exist." } }
```

| Status | `code` | Cause | Fix |
|---|---|---|---|
| 400 | `invalid_request` | Body isn't valid JSON, `prompt` is missing or empty, or `max_tokens` is outside 1–512. | Check the request body against the table above. |
| 401 | `unauthorized` | `Authorization` header is missing or the key is wrong. | Send `Bearer hamfest_demo_key`. |
| 404 | `model_not_found` | No model has that ID. | Call [List models](#list-models) and use an ID it returns. |
| 404 | `not_found` | The path or method doesn't exist. | Check for typos in the URL. |
