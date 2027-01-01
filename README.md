# Learn Cantonese

Hear a sentence, tap the matching picture, and the next one plays. When listening, the characters and jyutping stay hidden until you pick a picture. Then each part of the sentence shows with its meaning and whether it is the verb or the object, with a short grammar note, until you tap to go on. When speaking, you can reveal them yourself.

- **Listening** (ear): tap the picture that matches.
- **Speaking** (microphone): hear the sentence, tap the field, and repeat it with the microphone on a Cantonese keyboard. **Show the words** reveals the characters and jyutping, and they hide again for the next sentence. It marks each word your phone understood. This shows you were understood, not that every tone was right, because dictation guesses from context.
- **Progress** (list): every sentence with its listening and speaking status. Tap one to hear it.
- Open `index.html` in a browser. Your progress is kept on that device, in that browser. On an iPhone, add it to the Home Screen: Safari can clear a site's saved data after about a week without a visit.
- **Save progress** makes a small backup file and **Load progress** reads one. Loading keeps the better result for each sentence, so it never lowers your progress.
- `sentences.json` has each sentence's text, jyutping and meaning.
- `python3 record.py` records any sentence without a clip in `audio/`, with Google's older Standard-A voice at slow speed (the newer voices add a vowel to 唔 and 五). If you re-record clips, raise `v` in `clip()` in `index.html` and in `review.html`.
- To add a sentence, add it to `sentences.json`, to `S` and `PICTURES` in `index.html` (new words also need `SAY`, `SOUNDS` and `ICONS`, and new verbs need a meaning above `chunks()`; grammar notes are in `TIPS`), then record it.
- Sentences come in packs. Packs unlock in order and build on each other. A new sentence joins once the pack's newest one has been answered right twice in a row and at most one in five of the pack still needs practice. Practice sticks to sentences you haven't learned yet, and the weakest come up most. While a pack is being learned, about one question in four comes from other packs, but only for sentences there that were missed or may be fading. Learned sentences otherwise play only to fill a gap, so the same sentence never plays twice in a row.
- **Practicing again:** any finished pack can be practiced again from the progress page. A round plays each of its sentences until it is right, weakest first, then stops on the progress page. Nothing is ever due. `GAPS` holds how many days a sentence is likely to be remembered, and is only used to choose which older sentences to play.
- A new pack needs an entry in `PACKS`, and can use its own words and any from the packs before it. Add new sentences at the end of their pack. Finishing the current pack stops practice and opens the progress page, where the next pack can be started. A pack is finished once each of its sentences has been learned at some point, even if one is missed later. A sentence is learned once it has been right three times in a row, and said once it has been understood twice.

A Cantonese speaker checked the 50 sentences with an earlier voice. The current recordings have not been checked yet. `review.html` is a page for one: they hear each sentence, mark problems and send the results.
