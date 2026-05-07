# Unsloth Studio recipe templates (Route 2)

These JSON envelopes match the shape built by Unsloth Studio (`recipe` + `run` + `ui`), as in [unslothai/unsloth `build-payload.ts`](https://github.com/unslothai/unsloth/blob/main/studio/frontend/src/features/recipe-studio/utils/payload/build-payload.ts) and [`builders-seed.ts`](https://github.com/unslothai/unsloth/blob/main/studio/frontend/src/features/recipe-studio/utils/payload/builders-seed.ts) (`seed_type: "local"` uses a single absolute `path`).

## Before import

1. **`recipe.seed_config.source.path`** must be an **absolute path on the OS where Studio runs** (WSL). The committed JSON uses `/home/dlrego/te251-route2-unsloth-import/part25_section_seed.jsonl`; change the username and directory if your Linux user differs. If you leave the old placeholder string, `/api/data-recipe/validate` fails with *Path … is not a file* and the UI may show **Internal Server Error** on validate/preview.
2. Import via Studio UI (recipes export/import) or your automation; then **Validate**. Optional: `scripts/studio_validate_recipe.sh` (login + POST validate).

## Files

| File | Purpose |
|------|---------|
| `te251-route2-pass-through.recipe.json` | No LLM: one **expression** column copies `text`; satisfies seed **outgoing** edge; seed columns listed in `ui.seed_columns` match `prepare_unsloth_studio_import.py`. |
| `te251-route2-synthetic-qa-local.recipe.json` | **LLM structured** Q/A/quote from `section_id`, `title`, `text`; uses **`is_local`** provider (Studio Chat / local model per Unsloth `builders-model.ts`). |

Schema reference: Unsloth `recipe` payload types in [`payload/types.ts`](https://github.com/unslothai/unsloth/blob/main/studio/frontend/src/features/recipe-studio/utils/payload/types.ts).
