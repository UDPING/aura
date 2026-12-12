# Maintaining Aura

- Edit the canonical package in `skills/aura/`. Keep its folder name and SKILL.md name equal to `aura`. Treat local agent installation paths as generated copies or links.
- Keep the skill portable across languages, platforms and design-only tasks. Preserve the difference between matching an explicit target and redesigning a working product.
- Keep SKILL.md concise. Link deeper guidance and examples by relative path. Preserve existing reference IDs. Remove personal data and machine-specific paths from public materials.
- For a change, check internal links, exercise the affected workflow and run the skill validator when available. Test changed scripts with real input and a failure case.
- Verify discovery with `npx skills add . --skill aura --list`. Smoke-test installation in a separate temporary project. Keep README commands in sync.
- Review the staged diff and exclude local captures, caches and credentials. For authorized releases push normally to UDPING/aura and verify the remote commit and install. Never force-push over collaborators.
