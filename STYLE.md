# Style rules (apply to every video)

- **Demo org only.** Never capture a client's real data. No client or company names visible; replace names on screen with neutral samples (display-only, never saved to Zoho).
- **Nothing is saved in Zoho** during capture. Cancel and discard unsaved forms.
- **Voice**: one voice for the whole series (`af_heart`). Tone changes (warm, clear, bright, calm) come only from pitch, pace and gain. Never switch voices. No ElevenLabs (credits).
- **Sound**: voice plus click and key sounds only. No music.
- **Clicks must match targets exactly**, including while the page scrolls. Click fires at least 0.15 s after the cursor arrives. Run `shared/chk.py` and look at stills at every click time before the full render.
- **No custom-field sections** and no barcode talk in the item videos.
- **Structure**: title card, steps with a step chip and caption, closing card "UP NEXT: <next topic>".
- **Render once**: review stills first, then do one full render.
- **Name files** `Zoho_Books_-_<Topic>.mp4` (add `_v2` for revisions).
