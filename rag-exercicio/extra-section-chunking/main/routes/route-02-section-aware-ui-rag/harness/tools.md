# Route 02 Tools

- Python for extraction and validation.
- PyMuPDF 1.27.1 for local PDF text extraction.
- Stirling PDF for local diagnostics/OCR if needed.
- Unsloth Studio Data Recipes for the mandatory Route 2 UI/workflow.
- Pytest for extractor and validator tests.

## Local Unsloth Studio Environment

- Runtime: WSL2 `Ubuntu-24.04`.
- Install command: `curl -fsSL https://unsloth.ai/install.sh | sh`.
- System dependencies installed in WSL: `cmake`, `build-essential`, `libcurl4-openssl-dev`.
- Studio URL: `http://localhost:8888`.
- Health endpoint: `http://localhost:8888/api/health`.
- Detected hardware: CUDA on NVIDIA RTX A1000 6GB Laptop GPU.
- Route 2 seed copy in WSL: `~/te251-route2-unsloth-import/`.

If jobs or the recipe backend fail with **`No module named 'data_designer'`**, install NeMo Data Designer into the **Studio venv** and restart Studio:

```bash
source ~/.unsloth/studio/unsloth_studio/bin/activate
uv pip install data-designer
```

Use `pip install data-designer` only if that venv has `pip` (`python -m pip` may also be missing). (PyPI: `data-designer`; Python import: `data_designer`.)

## Tool Decision Rule

Route 2 must use Unsloth Studio. If Unsloth Studio hides internal retrieval or dataset settings, document that as an evaluation limitation instead of switching the route to Open WebUI. Open WebUI is reserved for Route 1.
