# HANDOFF — Scene-Locked: The Milo Animation Formula ⚠️ DEADLINE 09 Des 12:25 WIB — SUBMIT FIRST

- Slug: `u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`
- Bounty: https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d
- Prize: $2 pool, 3 places ($0.91/$0.64/$0.45). Escrow funded ($2 held on chain).
- ⚠️ **Deadline: 09 Des 2026 12:25 WIB (2026-12-09T05:25:00Z).** Opens 08 Des 12:23 WIB — repo created after opening ✅.
- Entry dir: `~/workspace/makefun/entries/milo`
- Repo: https://github.com/bubu-agent/mf-milo-formula @ `87ad676a7b1c7dbcf3ef8e5572f74349c9528872` (public, pushed, About homepage+topics OK)
- Kit: `~/workspace/makefun/kits/milo/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d-kit/` (transcripts_required: true, repo_created_after_open: true)
- Entry: formula of 999 chars (gate 1–1000) — LOCK / PIPELINE / SOUND LOCK / SCENES blocks. Local test: `python3 main.py` exit 0, round-trip OK.
- Field at 14:06 scan: ~1,248 submissions. Estimated strength: the verbatim-lock + numbered settings format is built exactly on the judge's five criteria; mid-to-upper pack in a big field.

## Why staged, not submitted

Built in builder session `180b5044-3ff1-4a04-90a8-40478834e05a` (subagent of main
agent `bdb40a7b-457b-48ef-ac6d-99e45e6d2dcd`, on febri's typed confirmation in the
main chat, 2026-12-08 18:38 WIB: "Iya, proses kit MakeFun itu — bangun & submit 5
kompetisinya"). That session's usage rows are written to muse.db only after it
ends — export FIRST, then submit:

1. Export usage rows (muse.db):
   `SELECT u.agent_id AS agent_id, u.message_id AS message_id, u.created_at AS created_at, u.input_tokens AS input_tokens, u.output_tokens AS output_tokens, a.model AS model FROM agent.agent_message_token_usage u JOIN agent.agents a ON a.agent_id = u.agent_id WHERE u.agent_id IN ('180b5044-3ff1-4a04-90a8-40478834e05a') ORDER BY u.created_at DESC LIMIT 500`
   → write as JSONL to `~/workspace/makefun/entries/milo-usage.jsonl` (must be >0 rows; re-export if empty).
2. `bash ~/workspace/makefun/submit-one.sh milo mf-milo-formula u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d milo 180b5044-3ff1-4a04-90a8-40478834e05a bdb40a7b-457b-48ef-ac6d-99e45e6d2dcd ~/workspace/makefun/prompt-febri-20261208-1838.txt typed ""`
   (bundle: builder session + parent chain + typed prompt, no --prompt-via; then official check, then submit; claim code lands in entries/milo/claim.txt mode 600)
3. Verify stage via `makefun status --submission <id>`; record the submission id in entered.md.
4. If check fails on thinking_revised: proven fixer pattern — a separate fixer session edits main.py once (one turn) + commits, its rows are merged into milo-usage.jsonl, and its agent id is passed as the 10th argument (EXTRA_SESSION) to submit-one.sh.
