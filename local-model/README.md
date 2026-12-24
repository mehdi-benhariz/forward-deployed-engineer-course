# Run the course with a free local model

The videos use [Granite 4 (3B)](https://ollama.com/library/granite4) through [Ollama](https://ollama.com). It's a 2.1 GB download and runs on a recent laptop.

1. Install Ollama from https://ollama.com/download.
2. Create the course model. This fixes the temperature and seed, so answers change less between runs.

   ```bash
   ollama pull granite4:3b
   ollama create course-model -f local-model/Modelfile
   ```

3. In `.env`, replace the `MODEL` line with these three:

   ```
   MODEL=course-model
   ANTHROPIC_BASE_URL=http://localhost:11434
   ANTHROPIC_API_KEY=local
   ```

The code doesn't change. Ollama accepts the same Messages API requests that the `anthropic` package sends.

A 3B model makes more mistakes than a large one. That's useful here, because the course is about catching mistakes.
