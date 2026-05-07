# Route 2 Studio eval — authentication OK, model not loaded

**Time:** 2026-05-03

- `.env` at `data/unsloth-studio-import/.env` is present and **non-empty**; login to `/api/auth/login` succeeds.
- `GET /api/inference/status` after login reports **no active model** (`active_model` empty / not loaded).
- `studio_route2_eval.py` exits with: *No active model in Studio. Load a model in the UI (or POST /api/inference/load) first.*
- `GET /api/inference/models` returned `{"object":"list","data":[]}` in this environment (no models enumerated via API at probe time).

**Next step:** In Unsloth Studio **Chat**, load a GGUF (e.g. same family as Route 1: Gemma 3 1B / Qwen2.5 0.5B / Llama 3.2 1B). Wait until inference status shows an active model, then re-run:

```powershell
cd C:\Users\Administrator\Documents\te-251\rag-exercicio
python extra-section-chunking\main\routes\route-02-section-aware-ui-rag\scripts\studio_route2_eval.py --studio-url http://127.0.0.1:8888
```
