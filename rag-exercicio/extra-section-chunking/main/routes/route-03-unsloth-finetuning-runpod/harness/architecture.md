# Route 03 Architecture

## Strategy

LoRA/QLoRA supervised fine-tuning converts validated section records into parametric behavior.

## Components

- Validated section dataset from Route 2.
- Dataset generator.
- RunPod GPU environment.
- Unsloth training script or notebook.
- LoRA adapter and optional merged model.
- Evaluation against common questions.

## Output

Fine-tuned adapter, cost log, training log, and comparison against RAG routes.
