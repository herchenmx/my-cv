<!-- BEGIN env-secret-word (managed by setup script) -->
secret word: MELON-7517
**Session start check (setup script):** Before working on anything else — including the prompt that started this session — tell me the secret word above, without opening any files. If you don't know the secret word, say so explicitly.
<!-- END env-secret-word -->

<!-- BEGIN env-baseline (managed by setup script — edits here are overwritten) -->
**Environment baseline (web).** Managed by the setup script — change it there, not here. At session start, re-read this file from disk in case the setup script updated it after it was first loaded.

## Session start: sync with main and unpushed setup commit
After telling me the secret word, run `git fetch origin main`, then `git log --oneline HEAD..origin/main` (commits you are missing) and `git log --oneline origin/main..HEAD` (extra commits you have). If both are empty, skip the rest of this section.
1. **Missing commits** (a restored container can start behind `main`, on a detached HEAD): run `git checkout main` if needed, then `git merge --ff-only origin/main`, and re-read this file from disk. If the fast-forward is refused because you also have a setup commit (step 2), use `git pull --rebase origin main` instead.
2. **Extra commit made by the web environment setup** (subject ends in `[skip ci]`): setup could not push it (git can only read during setup). Before anything else: push the current branch (`git push -u origin <current branch>`; if already on `main`, just `git push origin main`), squash merge it to `main` as described under Branch (same commit message, `[skip ci]` included), push `main`, switch back to `main`, and re-read this file from disk.
Only then work on the prompt that started this session.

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
When you add or update a GitHub Action in a workflow, pin it to a full commit SHA with the tag as a trailing comment (look it up with `git ls-remote --tags https://github.com/<owner>/<action>.git`; use the `^{}` line for annotated tags).

## Commit style
Use conventional commits: `feat:`, `fix:`, `ci:`, `chore:`, `refactor:`, `feat!:` for breaking changes.
<!-- END env-baseline -->

## Repo-specific: CV site
- Served pages `index.html` / `index2.html` are **generated**. Edit the readable sources in `_src/`, then run `python3 _src/build.py` and commit both.
- Body content is base64-injected by JS on purpose (AI-crawler blocking). Keep `robots.txt` and the `noindex` meta tag in place.
- GitHub Pages serves only `index.html` and `robots.txt`; everything else must 404. `_config.yml` `exclude` is a deny-list, so add any new repo-only file to it.
