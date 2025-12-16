from modelscope import snapshot_download

model_dir = snapshot_download(
    'LLM-Research/Meta-Llama-3-8B-Instruct',
    cache_dir='/root/autodl-tmp',
    revision='master'
)

print("Model downloaded to:", model_dir)
