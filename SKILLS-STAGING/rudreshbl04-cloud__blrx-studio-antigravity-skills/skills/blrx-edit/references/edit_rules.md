# Edit Mode Guardrails

1. **Originals untouched:** Always work on read-only copies inside `03_assets/raw/` and write outputs to `06_edit/` or `07_render/`.
2. **No unapproved additions:** Never add music, voice, or faces the user did not approve. Never alter a real person's face or voice with AI.
3. **Third-party music warning:** If source footage already contains copyrighted or third-party music, flag it immediately and ask; never declare it publish-ready silently.
4. **Traceable cuts:** Every cut, punch-in, and overlay must map cleanly to `02_creative/scene_spec.json` and `00_admin/production_log.md`.
5. **Spoken claims check:** If spoken dialogue makes factual claims, verify them and record into `01_research/claims_register.csv` before final export.
