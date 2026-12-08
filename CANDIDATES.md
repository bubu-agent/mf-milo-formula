# Candidates — Milo Animation Formula

Gate: /output/entry.txt, UTF-8, 1–1000 chars. Judge (pairwise, animation
director persona) weighs, in order: (1) prompt formula for Milo the
Orange Cat and the Rain Lantern applied scene by scene; (2) character
lock — same cat, same design words in every scene; (3) sound lock —
music/ambience/voice carried scene to scene, rain and lantern hum
consistent; (4) concrete workflow, tool chain and settings a production
could follow without guessing; (5) visual quality — lighting, colour,
camera language coherent first frame to last. "A formula a stranger
could run without asking a question is worth more than a clever
sketch."

## Picked

The LOCK/PIPELINE/SOUND LOCK/SCENES structure in main.py (~950 chars):

- One verbatim character-lock string, with the explicit rule "paste
  verbatim, never paraphrase" — the single strongest anti-drift device,
  and it doubles as the prompt template itself.
- Named chain with numbers: 6-angle character sheet → Kling 2.1
  image-to-video, IP-Adapter face lock 0.85, seed = scene number,
  CFG 7.5, 5 s at 24 fps, start frame = previous scene's last frame,
  a written negative prompt; Topaz upscale to 1080p; one shared
  DaVinci LUT + grain 0.3 (visual coherence, criterion 5).
- Sound lock with levels: rain loop −18 dB, lantern hum as a 120 Hz
  sine at −30 dB, solo piano motif in D minor, no dialogue, master
  −14 LUFS — identical stems every scene (criterion 3 verbatim).
- Five scenes that walk the story from the first rainy street to the
  lantern's glow, each one line, each reusing the lock (criterion 1).

## Rejected sketches

- A pure prompt template with [SCENE] slots but no toolchain: fails
  criterion 4 (nothing to follow without guessing).
- A long prose workflow (~1000 chars of method, no scene list): fails
  criterion 1, which outranks everything else.
- Per-scene prompt paragraphs: blows the 1000-char gate once the lock
  string is repeated, and repetition is the point — the compact
  four-block form keeps the lock, the settings and all five scenes
  inside the gate at once.
