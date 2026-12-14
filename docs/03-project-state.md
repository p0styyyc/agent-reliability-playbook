# 03 — Project state: one current truth, clearly marked

## The incident

A listing project accumulated five editions of A+ content, two sets of main
images (original and corrected), and three generations of copy. Each was
"the latest" at some point. The human's real risk wasn't bad work — it was
uploading a superseded edition, or pasting a voided title, because nothing
on disk said which version was alive.

## The principle

Agents produce versions faster than humans can track them. Without explicit
state management, the filesystem becomes a museum of plausible-looking
answers. **The current truth must be singular, findable, and labeled.**

## The practice

1. **One canonical pack.** Deliverables live in one clearly named folder
   ("the upload pack"), rebuilt whenever contents change. Everything else is
   working material.
2. **A manifest that tells the truth.** Every file in the pack is listed
   with its purpose and status; hashes or sizes let anyone confirm the pack
   on disk matches the manifest. See `templates/project-manifest.md`.
3. **Superseded artifacts get banners, not deletion.** Old files that a
   human might still open carry a visible "SUPERSEDED — DO NOT USE, use X
   instead" header. Deleting history is also fine; leaving it unlabeled
   is not.
4. **A START_HERE that answers three questions**: What do I use? What do I
   not use? What's still missing? Updated every time the pack changes.
5. **State survives context loss.** Assume the agent's conversation memory
   will be compacted, restarted, or handed off. The pack + manifest +
   START_HERE must let a fresh agent (or the human) reconstruct "where are
   we" without the chat history.
6. **Corrections propagate.** When a fact changes (a rule, a spec), update
   every artifact that encoded it — templates and checklists included — or
   the error regenerates on the next run.

## The test

Hand the project folder to someone who has never seen the conversation.
Can they, in two minutes, identify the current deliverable, the dead
versions, and the open items? If not, the state discipline has failed —
no matter how good the work inside is.
