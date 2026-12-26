# Learn Cantonese

Hear a sentence, tap the matching picture, and the next one plays. No characters or translations are shown.

- **Listening** (ear): tap the picture that matches.
- **Speaking** (microphone): hear the sentence, tap the field, and repeat it with the microphone on a Cantonese keyboard. It marks each word your phone understood. This shows you were understood, not that every tone was right, because dictation guesses from context.
- **Progress** (list): every sentence with its listening and speaking status. Tap one to hear it.
- Open `index.html` in a browser. Your progress is kept on that device, in that browser. On an iPhone, add it to the Home Screen: Safari can clear a site's saved data after about a week without a visit.
- **Save progress** makes a small backup file and **Load progress** reads one. Loading keeps the better result for each sentence, so it never lowers your progress.
- `sentences.json` has each sentence's text, jyutping and meaning.
- `python3 record.py` records any sentence without a clip in `audio/`, with Google's Kore voice at slow speed.
- To add a sentence, add it to `sentences.json`, to `S` and `PICTURES` in `index.html` (new words also need `SAY`, `SOUNDS` and `ICONS`), then record it.
- Sentences come in packs. Packs unlock in order and build on each other. A new sentence joins once the pack's newest one has been answered right twice in a row and at most one in five of the pack still needs practice. About one question in four comes from other packs, and finished packs keep coming back.
- **Reviews:** a learned sentence comes back after 1 day, then 3, 7, 14, 30, 60 and 120 days (`GAPS`), moving up each time it is right on its day. After a miss on its day it has to be learned again and drops two steps. Misses on other days leave the schedule alone. Reviews due today take about half the questions until they are done.
- A new pack needs an entry in `PACKS`, and can use its own words and any from the packs before it. Add new sentences at the end of their pack. A pack is finished once each of its sentences has been learned at some point, even if one is missed later. A sentence is learned once it has been right three times in a row, and said once it has been understood twice.

The Cantonese has not been checked by a fluent speaker yet. `review.html` is a page for one: they hear each sentence, mark problems and send the results.
