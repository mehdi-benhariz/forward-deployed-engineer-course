# Lesson 1: when something goes wrong

## `TypeError: "Could not resolve authentication method. Expected one of api_key, auth_token, or credentials to be set..."`

**Why:** No model is set up yet.

**Fix:** Copy `.env.example` to `.env`. Then either sign in with `ant auth login`, set `ANTHROPIC_API_KEY`, or follow `local-model/README.md`.

## `anthropic.APIConnectionError: Connection to 127.0.0.1:... failed: [Errno 61] Connection refused`

**Why:** Your code is pointing at a local model that isn't running.

**Fix:** Start Ollama, and check that the port in `ANTHROPIC_BASE_URL` is the one it uses (11434 unless you changed it).

## `anthropic.NotFoundError: 404 model '...' not found`

**Why:** The name in `MODEL` doesn't exist where you're sending the request.

**Fix:** For the local model, run `ollama create course-model -f local-model/Modelfile`. For Claude, copy the model ID exactly.
