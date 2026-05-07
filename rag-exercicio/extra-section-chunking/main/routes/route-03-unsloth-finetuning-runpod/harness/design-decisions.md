# Route 03 Design Decisions

## R3-DD-001 - No Training Before Section Validation

- Decision: do not generate SFT datasets before Route 2 section validation passes.
- Reason: extraction errors can become training errors.
- Status: accepted.

## R3-DD-002 - Start With LoRA/QLoRA

- Decision: use adapter-based fine-tuning rather than full fine-tuning.
- Reason: lower cost and lower risk of catastrophic forgetting.
- Status: accepted.
