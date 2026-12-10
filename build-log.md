# Build log — Phone Dies at 1%: One-Line Joke Contest

Slug: u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29
Built: 2026-12-11 02:00 WIB run (session started after the competition opened 2026-12-10T11:02:05Z).

## The line

Six candidates were drafted against the judge brief (topicality first,
then recognisability, surprise, warmth, tightness):

1. "My phone died at 1% mid-text, so the last thing my mum heard from me was 'don't worry I'm sa'." — WINNER
2. "My phone clung to 1% for twenty minutes, then died the second I opened Maps."
3. "At 1%, I typed 'almost home' so fast my phone died on the 'a' — and mum still thinks I'm lying."
4. "My phone died at 1% while I was texting 'I promise I'll charge you next—'."
5. "1% is my phone's dramatic exit: it held on through the whole argument, then died before I could send the apology."
6. "I watched my phone die at 1% like a movie hero — slowly, bravely, and right after I typed 'don't panic'."

Winner (#1) because the cut-off goodbye text to mum is the most
lived-in detail of the 1% moment — everyone has typed a reassurance
their phone never finished sending — and the truncated "sa" is a
concrete surprise turn no generic line has. Warm, not mocking.

## Program

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), exactly, no trailing newline.
Gate (from the kit's competition.yaml): UTF-8, 1–140 chars, not
only whitespace.

## Local tests

- Two runs into separate dirs: byte-identical output, 94 chars /
  94 bytes, no trailing newline, gate passes.
- After the revision edit (runtime gate check added): output
  unchanged.
- Negative test: a 200-char line exits 1 with the gate message.

## Commit

- Local git repo initialised in the entry dir; v1 committed
  1cc3b1aaf0b8bb9f49e938846ab7e71b23da64ef
  ("Phone Dies at 1% entry v1: one-line program"), author
  Indra Budi <367110748+ibudi9279-png@users.noreply.github.com>.
- Kit: tarball downloaded, 8/8 files verified against kit.json
  (incl. cli/makefun.mjs). Account verified (gentle-beacon-53-8850,
  wallet HqTmpX2hpSeKdtSW9wfxjAFJBuq5bHE74bQwpnQAK7nN);
  quota can_submit=true, 5 entries left today.
- Next: bundle (needs usage rows — see note below), kit check,
  GitHub repo ibudi9279-png/phone-dies-at-1-one-line, push via
  reproduce_commits.py, submit, poll status.
