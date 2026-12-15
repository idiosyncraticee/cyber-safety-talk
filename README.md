# Cyber safety talk: staying safe from hackers and scams

A free, ready-to-give one-hour talk that helps older adults keep criminals out of their phone, email and bank accounts. It covers both halves of the problem: getting hacked (someone gets into your accounts) and getting scammed (someone talks you into sending money or information). For the audience it is called "Staying safe from scams", since that is the word people already worry about. It comes with 10 large-print slides with speaker notes, a two-sided handout to keep by the phone, a full talk plan and a short announcement.

It was written for, and given at, a retirement community. It works for any group that isn't comfortable with technology, including people in the early stages of memory loss and the family members who help them.

## What people leave with

**Two things to do every time someone calls, texts or emails:**

1. Never tell anyone a password, or a code that came by text message.
2. If they ask for money or information: hang up, and call the number on the back of your bank card.

**Four things to set up once, with a family member's help if needed:**

1. Turn on automatic updates on your phone, tablet and computer.
2. Give your email and your bank each their own password. Write them in a notebook that stays at home.
3. Turn on two-step sign-in for your email and your bank.
4. Call your cell phone company. Ask them to turn on number lock and set a PIN.

Plus: a voice, a photo or a video can be fake (with a live demo of a computer-made voice), a family secret word, and exactly who to call if it already happened.

## What's in here

| File | What it is |
| --- | --- |
| [talk-plan.md](talk-plan.md) | The whole talk: the rules, why they're in this order, every slide with what to say, the question-and-demo half, likely questions and answers, and who to call. Start here. |
| [slides/deck.html](slides/deck.html) | The 10 slides, ready to present. Open it in any web browser. |
| [slides/slides.md](slides/slides.md) | Every slide's exact words, picture and speaker notes, plus the design rules (type size, contrast, plain words). Use it to rebuild the deck in Google Slides, PowerPoint or Keynote, by hand or with an AI slide tool. |
| [slides/src/](slides/src/) | The source for `deck.html`: one HTML file per slide and one shared stylesheet. |
| [handout/scam-safety-handout.pdf](handout/scam-safety-handout.pdf) | The two-sided, large-print handout, ready to print (US Letter). |
| [handout/handout.md](handout/handout.md) | The handout's text, for editing or translating. |
| [announcement.md](announcement.md) | A short paragraph to invite people. |

## How to give the talk

**The hour:** 30 minutes of slides, then 15 minutes of questions, 10 minutes showing settings on your own phone on the projector, and 5 minutes for everyone to fill in the three blank lines on their handout. Slide 10, with the hotline number, stays on screen for the whole second half.

**Before the day:**

1. Read [talk-plan.md](talk-plan.md) once through, then practice with the speaker notes.
2. Put your name in the welcome line on slide 1 (in `slides/src/slides/cover.html`, then rebuild; see below) and in the announcement.
3. Make your voice demo clip for slide 8 (see "The voice demo" below).
4. Check every phone number on the handout and slide 10 against the organization's own website. They were correct in November 2026; numbers and hours change.
5. Print one handout per person, two-sided, plus spares. Bring pens.
6. Test the projector, and how you'll show your phone on it.

**Presenting `deck.html`:** open it in a browser and press F for full screen. Right arrow, space or a click moves forward; left arrow moves back; N shows the speaker notes. To print the slides or save them as a PDF, use the browser's Print command.

**If the projector fails:** hold up the handout and teach from it. The slides use the same words on purpose.

## The voice demo

Slide 8 has an empty, dashed box for a short audio clip of a voice that a computer made. Each presenter makes their own; none is included here.

- Use your own voice, or the voice of someone who said yes. Never copy the voice of a resident's family member.
- Have it say something a scammer would say, like a grandchild in trouble asking for money.
- Say before you play it that a computer made it, and say it again after, so nobody leaves remembering the fake call as real.

## Adapting it

- **Your name and town:** slide 1's speaker note, the announcement, and the welcome line in the talk plan have `[your name]` placeholders.
- **Outside the United States:** the hotline, AARP, FTC, FBI and credit bureau numbers are US only, and the cell phone company lock names are for Verizon, T-Mobile and AT&T. Swap in your country's numbers and carriers on the handout, slide 6, slide 10 and the talk plan's "Who to call" table.
- **Time zone:** the hotline hours ("Weekdays, 7 to 3") are Pacific time.
- **Android or other phones:** slide 3 shows the iPhone path to automatic updates. For other devices the notes say: open Settings and search for the word "update".
- **Keep the words plain.** The talk avoids jargon on purpose: "two-step sign-in", not "2FA"; "a computer made this voice", not "deepfake". [slides/slides.md](slides/slides.md) has the full list of words to use and avoid. Please keep it that way, and keep the slides and the handout in the same words so people recognize them later.

The example sign-in code (482913) on slide 5 and the package link on slide 9 are made up on purpose.

## Editing the slides

Edit the files in `slides/src/slides/` (one per slide) and `slides/src/deck.css`, then rebuild `deck.html`:

```
python3 slides/build.py
```

It needs only Python 3, with nothing to install. The slide order is the `ORDER` list at the top of `slides/build.py`. The deck loads the Atkinson Hyperlegible font from Google Fonts when online and falls back to Verdana offline.

## Contributing

Corrections are welcome, especially a changed phone number, a setting that moved, or a better plain-language way to say something. Open an issue or a pull request.

## License

The talk, slides, notes, handout and announcement are licensed under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0): use them, change them and share them, for any purpose, as long as you give credit. `slides/build.py` is under the MIT License. See [LICENSE](LICENSE).

This talk is general safety education, not legal or financial advice.
