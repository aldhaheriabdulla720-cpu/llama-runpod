FROM nvidia/cuda:12.1.1-runtime-ubuntu22.04

RUN apt-get update && apt-get install -y \
    git python3 python3-pip && \
    rm -rf /var/lib/apt/lists/*

# Install PyTorch
RUN pip install torch torchvision torchaudio --extra-index-url 
https://download.pytorch.org/whl/cu121

# Install HuggingFace Transformers + RunPod SDK
RUN pip install transformers accelerate safetensors runpod

WORKDIR /app
COPY handler.py /app/

CMD ["python3", "-u", "handler.py"]


