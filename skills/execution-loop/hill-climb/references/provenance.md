# Provenance

Imported from [Bil0000/Hill-Climb](https://github.com/Bil0000/Hill-Climb/tree/84b95909383379d4a84ad02ecadf928aba6b3b9b/skills/hill-climb)
at commit `84b95909383379d4a84ad02ecadf928aba6b3b9b` under MIT. The
upstream license is bundled as [LICENSE.txt](LICENSE.txt). The Python
scripts and check reference are unmodified. Local additions: scope and execution
guidance in SKILL.md, Codex agent metadata, this record and the catalog entry.

`scripts/climb.py` runs the selected shell check and uses Git to keep or
roll back a trial. Some operations intentionally remove untracked files.
`scripts/judge.py` can invoke another model CLI with candidate file paths;
it is optional, not needed for deterministic engineering checks, and must
not be used for private material without permission. Nothing runs during
Executor discovery; scripts are fetched as skill files and run by the
authorized local harness when needed.
