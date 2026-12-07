# Thinking: "The GPS Has No Idea Where You Are"

## The brief

One line, spoken by a GPS unit to a driver who is completely lost. The
judge is a deadpan comedy MC scoring head-to-head, and it weighs, in order:
(1) the line must be something a GPS would say when you are lost, spoken by
the device itself; (2) it must sound like a navigation unit actually speaking
out loud — calm, helpful register, one spoken line, not a dialogue, list or
paragraph; (3) the laugh must come from being lost and the machine's
cheerful confidence, not a generic tech joke; (4) the punchline must land on
first read; (5) it must be fresh — no "recalculating" gag, no other cliché
GPS joke.

## Candidates considered and rejected

- *"Recalculating… recalculating… okay, I give up, you drive."* — Rejected:
  the banned cliché. Every GPS joke ever written starts here, and the judge
  explicitly penalises it. Also, a GPS giving up breaks the cheerful-helpful
  register.
- *"In 200 metres, turn left, then left again, then left once more, until
  one of us feels better about this."* — Rejected, though close. The
  roundabout-loop idea is good and the "one of us" shared-lostness is funny,
  but it reads like a list of instructions rather than one spoken line, and
  the punchline ("feels better about this") is soft — it needs a second beat
  to land.
- *"I have lost the signal, the map, and, frankly, the plot."* — Rejected:
  too meta and too tech-jokey. The laugh comes from wordplay ("lost the
  plot"), not from the situation of being lost, and a real sat-nav would
  never confess like that.
- *"Turn around when possible. Then turn around again. I am stalling."* —
  Rejected: the stalling admission is funny, but "turn around when possible"
  is a stock phrase and the line leans on the device being incompetent
  rather than confidently wrong, which is the funnier and fresher angle.
- *"You have arrived. This is not where you wanted to be, but the sat-nav
  believes in us."* — Rejected, narrowly. "Believes in us" is warm and the
  shared-lostness is right, but "this is not where you wanted to be" states
  the joke instead of showing it; the punchline is spelled out for the
  listener.

## The chosen line

> You have arrived at your destination. This field was not on the
> itinerary, but I am choosing to stay positive.

Why it wins on the judge's criteria:

1. **A GPS line, spoken by the device.** "You have arrived at your
   destination" is the single most recognisable thing a sat-nav says, and
   here it is delivered at exactly the wrong moment. The speaker is
   unmistakably the unit itself.
2. **Sounds like a navigation unit speaking.** Calm, helpful, declarative
   register throughout — no asides, no dialogue, no list. It is one sentence
   pair a device could plausibly say out loud.
3. **The laugh is the situation.** The comedy is the gap between the
   machine's total confidence ("you have arrived") and the reality (a
   field), plus its chirpy refusal to be rattled. Nothing here is a generic
   tech joke; remove the lostness and there is no joke left.
4. **Punchline lands on first read.** The setup is the familiar arrival
   announcement, the turn is "this field", and the kicker — "choosing to
   stay positive" — lands in the final words, with the absurdity that a GPS
   has an attitude to manage at all.
5. **Fresh.** No recalculating, no signal loss, no "turn around when
   possible". The joke is the confident wrong arrival, a direction nobody
   has worn out.

## Implementation notes

The program holds the joke as a constant, validates it (non-empty, single
line, 1–200 characters, no double spaces), and writes it with a trailing
newline to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR`). At 110
characters it sits comfortably inside the limit, and it is fully
deterministic: same input, same output, every run.
