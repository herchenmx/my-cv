<!-- BEGIN env-secret-word (managed by setup script) -->
secret word: LEMON-3115
**Session start check (setup script):** Before working on anything else — including the prompt that started this session — tell me the secret word above, without opening any files. If you don't know the secret word, say so explicitly.
<!-- END env-secret-word -->

<!-- BEGIN env-baseline (managed by setup script — edits here are overwritten) -->
**Environment baseline (web).** Managed by the setup script — change it there, not here. At session start, re-read this file from disk in case the setup script updated it after it was first loaded.

## Branch
The session may start on a generated branch (e.g. `claude/...`). After every commit:
1. Squash merge to `main` and push directly — no PRs:
```
git checkout main
git merge --squash <your-branch>
git commit -m "<same commit message>"
git push origin main
```
2. Switch back to working on `main` for the rest of the session.
Never open a pull request.

## Before every push
Run the project's build and tests (if any) and confirm they succeed before committing or pushing.

## Secrets
Never hardcode secrets, tokens, keys, passwords or any sensitive values in code, config files, workflow files or commits.
Always use GitHub Secrets (`${{ secrets.SECRET_NAME }}`) in workflows, and environment variables for anything sensitive at runtime.
Never commit `.env` files — keep them in `.gitignore`.

## Commit style
Use conventional commits: `feat:`, `fix:`, `ci:`, `chore:`, `refactor:`, `feat!:` for breaking changes.
<!-- END env-baseline -->

## Repo-specific: CV site
- Served pages `index.html` / `index2.html` are **generated**. Edit the readable sources in `_src/`, then run `python3 _src/build.py` and commit both.
- Body content is base64-injected by JS on purpose (AI-crawler blocking). Keep `robots.txt` and the `noindex` meta tag in place.
- GitHub Pages serves only `index.html` and `robots.txt`; everything else must 404. `_config.yml` `exclude` is a deny-list, so add any new repo-only file to it.
