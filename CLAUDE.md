# Working rules for Claude (two accounts work here at the same time)

Read README.md and STYLE.md first.

## Avoid collisions
- **Claim a topic before starting**: edit its row in TOPICS.md (put your name or account label in "Owner", status IN PROGRESS), commit and push that change straight to `main` first.
- **One branch per video**: `video/NN-slug`. Work only inside `videos/NN-slug/` for that video.
- **Never edit another owner's video folder.** Shared code lives in `shared/`: change it only through a small pull request that explains what changed, so the other side can pull it.
- Rebase on `main` often: `git pull --rebase origin main`.
- Merge by pull request, reviewed by the other account. Do not force-push `main`.
- Commit small and often, with clear messages. Do not commit renders, audio, model files or any secrets or client data.

## Hand-offs
- When a video is delivered, set its status to DONE in TOPICS.md and note the delivered file name.
- Decisions that affect every video (new rule, new voice setting, new transition) go into STYLE.md in the same pull request that uses them.

## Capture safety
Use the demo org only. Verify focus before typing into Zoho (keystrokes can trigger shortcuts). Always cancel and discard.
