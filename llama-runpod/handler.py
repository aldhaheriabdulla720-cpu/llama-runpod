import runpod
from transformers import pipeline

# Load LLaMA 2 (7B Chat)
generator = pipeline(
    "text-generation",
    model="meta-llama/Llama-2-7b-chat-hf",
    device_map="auto"
)

def handler(event):
    prompt = event["input"].get("prompt", "Write me a viral YouTube short 
caption")
    max_tokens = int(event["input"].get("max_tokens", 200))

    response = generator(
        prompt,
        max_new_tokens=max_tokens,
        do_sample=True,
        temperature=0.7,
        top_p=0.9
    )[0]["generated_text"]

    return {"prompt": prompt, "output": response}

runpod.serverless.start({"handler": handler})


