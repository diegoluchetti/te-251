# Route 2 Studio eval — run not executed

**Time:** 2026-05-03 (automated attempt from harness)

**Reason:** `data/unsloth-studio-import/.env` exists but is **empty** (0 bytes), so `UNSLOTH_STUDIO_PASSWORD` was never set. `~/.unsloth/studio/auth/.bootstrap_password` was also absent in WSL.

**Fix:** Save a single line in `.env` (UTF-8, no BOM), for example:

```text
UNSLOTH_STUDIO_PASSWORD=your_actual_studio_password
```

Then re-run:

```powershell
cd c:\Users\Administrator\Documents\te-251\rag-exercicio
python extra-section-chunking\main\routes\route-02-section-aware-ui-rag\scripts\studio_route2_eval.py --studio-url http://127.0.0.1:8888
```

**Preconditions:** Studio health `200` on `http://127.0.0.1:8888/api/health` (verified); a **model must be loaded** in Studio before the script runs.
