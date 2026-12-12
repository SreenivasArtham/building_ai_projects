import asyncio
import time
from groq import AsyncGroq
from config import GROQ_API_KEY, GROQ_MODEL_NAME 

groq_client = AsyncGroq(api_key=GROQ_API_KEY) 

async def call_groq_llm(prompt: str):
    start_time = time.perf_counter()
    first_token_time = None
    token_count = 0
    prompt_tokens = 0
    completion_tokens = 0

    stream = await groq_client.chat.completions.create(
        model=GROQ_MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        stream=True,
    )

    async for chunk in stream:  # Added 'async'
        if chunk.choices and chunk.choices[0].delta.content:
            if first_token_time is None:
                first_token_time = time.perf_counter()
            token_count += 1

        # Usage stats arrive in the final chunk (or x_groq.usage in some Groq SDK versions)
        if getattr(chunk, "usage", None):
            prompt_tokens = chunk.usage.prompt_tokens
            completion_tokens = chunk.usage.completion_tokens

    end_time = time.perf_counter()
    
    # Fallback to total_tokens/chunk count if usage wasn't returned
    final_completion_tokens = completion_tokens or token_count
    ttft = (first_token_time - start_time) if first_token_time else (end_time - start_time)
    decode_time = (end_time - first_token_time) if first_token_time else 0
    tokens_per_sec = final_completion_tokens / decode_time if decode_time > 0 else 0

    print(f"Prompt Tokens: {prompt_tokens}")
    print(f"Completion Tokens: {final_completion_tokens}")
    print(f"TTFT (Prefill + Queue + Network): {ttft:.2f}s")
    print(f"Total Time: {end_time - start_time:.2f}s")
    print(f"Decoding Speed: {tokens_per_sec:.2f} tokens/sec")

if __name__ == "__main__":
    asyncio.run(call_groq_llm("Explain prefill vs decoding in two sentences."))
