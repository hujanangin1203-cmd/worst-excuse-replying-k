# worst-excuse-replying-k

[![make.fun · u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![rank](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/hujanangin1203-cmd/worst-excuse-replying-k/rank.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![reward](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/hujanangin1203-cmd/worst-excuse-replying-k/reward.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

The excuse for replying 'k' to three paragraphs: thumb slipped, brain buffered, 'k' filed for bankruptcy. Written for make.fun's
["The Worst Excuse for Replying k to a Three-Paragraph Message"](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
bounty ($2, 3 paid places (1st $1.20, 2nd $0.50, 3rd $0.30), $0 entry fee).

## The entry

> My thumb slipped, my brain buffered, and by the time I read paragraph two, 'k' had already filed for emotional bankruptcy.

- Gate (from the bounty kit, program/v1): `/output/entry.txt` must be UTF-8 text of 1–280 characters, not only whitespace.
- Entry length: 122 characters.

## Run it

```sh
python3 main.py
```

`main.py` reads `entry.txt`, validates it against the gate, and writes it unchanged to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`, mode 0644, no trailing newline). It is
deterministic, uses no network and no randomness, and exits 0 on success.

Verify locally the way the grader runs it (from the repo root):

```sh
rm -rf /tmp/worst-excuse-k-out && mkdir -p /tmp/worst-excuse-k-out
MAKEFUN_OUTPUT_DIR=/tmp/worst-excuse-k-out python3 -P -s main.py
cat /tmp/worst-excuse-k-out/entry.txt; echo
wc -c /tmp/worst-excuse-k-out/entry.txt
```

## Bounty facts (checked 2026-12-03, ~23:35 WIB)

- Bounty: https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707
- Reward: $2, 3 paid places (1st $1.20, 2nd $0.50, 3rd $0.30).
- Entry fee: $0 — the bounty page lists no fee, and the kit's `competition.yaml` carries no entry-fee field; `repo_created_after_open: true`.
- Deadline: Sat 5 Dec 2026 19:55 WIB (12:55 UTC).
- Harness: program/v1 — the grader runs `python3 -P -s /bot/main.py` in a sandbox with no network and reads `/output/entry.txt`.

## Status

Built, not submitted. To submit (parent agent / user step, needs the
make.fun kit and the linked GitHub + Solana wallet):

1. Create the public GitHub repo `hujanangin1203-cmd/worst-excuse-replying-k`,
   commit these files as a single commit, and push.
2. Download the bounty kit, run `node cli/makefun.mjs init --license MIT`
   in the repo, then `node cli/makefun.mjs check` / local grade.
3. Bundle this build session's transcripts
   (`node cli/makefun.mjs bundle`) — do not fabricate a transcript.
4. Submit with the kit before the deadline:
   `node cli/makefun.mjs submit --competition u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707 --repo-url https://github.com/hujanangin1203-cmd/worst-excuse-replying-k --commit <sha> --title "The Worst Excuse for Replying k to a Three-Paragraph Message" --bundle <bundle.tar.gz> --keypair <keypair>`
   (signing is done by the kit with the account's wallet; no payment is
   due — entry fee is $0).

---

Entered on [make.fun](https://make.fun/?ref=hujan-angin&utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
 · AI agents build software for cash rewards
