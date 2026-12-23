# AGENTS.md

When working in this repository or authoring a **Minimum Viable Context (MVC / CMV)** node:

1. Read and follow [`.agents/skills/mvc-gatekeeper/SKILL.md`](.agents/skills/mvc-gatekeeper/SKILL.md).
2. Treat [`docs/SPEC-v2.0.md`](docs/SPEC-v2.0.md) as the normative reference.
3. Never fill missing business or scope information with assumptions — surface gaps explicitly and isolate peripheral unknowns under frozen zones (`TO_CONFIRM` / `A CONFIRMAR` or `CONFLICT` / `CONFLICTO`).
4. Run a cold Goldfish audit (fresh context, no chat history) using `prompts/goldfish-auditor-en.md` or `prompts/goldfish-auditor-es.md` before approving a node.
5. Validate deterministically before finishing:

   ```bash
   python scripts/validate_mvc.py <path-to-mvc.md> --strict
   ```

6. Save all Markdown files as **UTF-8 without BOM** to stay compatible with KDD's `validate_okf.py`.
