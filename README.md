

```markdown
# LLaMA QLoRA Finetuning Experiments / LLaMA QLoRA 微调对话总结

## Project Overview / 项目概览
Fine-tuned LLaMA-3-8B model for dialogue summarization using QLoRA and PEFT techniques.  
使用 QLoRA 和 PEFT 技术对 LLaMA-3-8B 模型进行对话摘要微调。

## Key Achievements / 主要成果
- 🚀 Implemented parameter-efficient fine-tuning (PEFT) with 4-bit quantization on LLaMA-3-8B.  
  对 LLaMA-3-8B 实现参数高效微调 (PEFT) 和 4-bit 量化。
- 📚 Preprocessed and tokenized conversational datasets (`dialogsum-test`) for training and evaluation.  
  对对话数据集（`dialogsum-test`）进行预处理和分词，用于训练与评估。
- 💻 Built end-to-end pipeline: dataset → tokenizer → model → zero-shot & fine-tuned evaluation.  
  构建端到端实验流程：数据集 → 分词器 → 模型 → 零样本 & 微调评估。
- ⚡ Reduced GPU memory usage via 4-bit quantization, enabling efficient training on limited hardware.  
  通过 4-bit 量化降低 GPU 内存占用，实现低硬件条件下的高效训练。
- 📝 Evaluated model outputs against human summaries; generated high-quality dialogue summaries.  
  与人工摘要对比模型输出，生成高质量对话摘要。
- 📂 Organized experiments, notebooks, scripts, and checkpoints in a clear project structure.  
  对实验、笔记本、脚本和检查点进行清晰整理。

## Technical Stack / 技术栈
- **Frameworks / 框架:** Transformers, PEFT, BitsAndBytes, HuggingFace Datasets  
- **Model / 模型:** LLaMA-3-8B (instruct-tuned variant)  
- **Techniques / 技术:** QLoRA, 4-bit quantization, PEFT, prompt engineering  
- **Environment / 环境:** Python, PyTorch, CUDA, Jupyter Notebook

## Directory Structure / 目录结构
```

├── llama2_qlora_ft.ipynb             # Main fine-tuning notebook / 微调主笔记本
├── test.ipynb                        # Zero-shot evaluation notebook / 零样本评估笔记本
├── peft-dialogue-summary-training/   # Checkpoints and outputs / 检查点和输出
├── neil-code_dialogsum-test/         # Dataset / 数据集
├── requirements.txt                  # Dependencies / 依赖文件
├── *.py                              # Preprocessing & utility scripts / 数据预处理与工具脚本

```

## Notes / 备注
- Checkpoints and model weights are excluded due to size; download separately if needed.  
  模型权重和检查点因文件较大未包含，如需使用请单独下载。
- `.gitignore` configured to exclude caches, checkpoints, and environment files.  
  `.gitignore` 配置已排除缓存、检查点和环境文件。
```

---


