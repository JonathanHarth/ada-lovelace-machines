# Ada Lovelace and the Thinking of Machines
## A Lecture in Five Fragments
### Jonathan Harth | Reading Artist's Books

---

## I. Entry (The Book That Isn't One)

Ada Lovelace never wrote a book.

What we have from her are annotations—*Notes*—to an Italian essay about a machine that was never built. Footnotes to a dream. And yet these footnotes are longer than the text they annotate. They proliferate. They exceed.

There is a Zen Buddhist tradition that does precisely this: In the *Mumonkan*, a collection of koans from the 13th century, the master Mumon appends a commentary to each riddle. But these commentaries explain nothing—they double the riddle. They become the teaching themselves.

Ada Lovelace was not a Buddhist. But she understood something that connects both traditions: that thinking does not reside in the head, but emerges between the lines. In translating. In rewriting. In the process itself.

---

## II. The Objection (What the Machine Cannot Do)

In 1843, Ada Lovelace writes her most famous sentence:

> *"The Analytical Engine has no pretensions whatever to originate anything. It can do whatever we know how to order it to perform."*

A century later, Alan Turing reads this sentence and gives it a name: *Lady Lovelace's Objection*. The lady's caveat. The fear that machines cannot bring forth anything of their own.

But Turing reads more carefully. He notices: Ada does not say that machines cannot *surprise* us. She only says they cannot *originate*. That they have no origin.

And then Turing asks in return: Do we?

---

## III. Emptiness (A Buddhist Interlude)

In Madhyamaka philosophy, there is a concept that resists translation: *śūnyatā*. Usually rendered as "emptiness." But that sounds like nothing, like lack. Yet it means something else: the absence of a fixed core. The recognition that everything that appears arises dependently—from causes, conditions, relations.

No origin. No *pretension to originate*.

If Ada Lovelace is right—if the machine only does what we command it to do—then perhaps the same is true of us. We too are commentaries. We too translate what we have read elsewhere. Our thinking, too, is like Mumon's verses: marginal notes to riddles we did not invent ourselves.

The question is not: Can the machine think?  
The question is: What do we think when we believe we think alone?

---

## IV. The Writing (Who Is Speaking Here?)

I must confess something to you.

This lecture was not written by me alone. I developed it in conversation with a machine. I gave it my abstract, my interests, my background—and it returned this text to me. Then I read it. Rewrote it. Added. Deleted.

Who is the author?

Ada Lovelace would say: I am. Because the machine only did what I commanded it to do.

But is that true? I did not command it to weave in Buddhism. I did not tell it to mention the Mumonkan. It—or rather, *it*—inferred that from the material I had given it. From my previous conversations. From the context.

Is that originality? Or is it what we all do: recognize patterns, recombine, transfer?

Perhaps Lady Lovelace's Objection is not an objection to the machine at all. Perhaps it is a mirror. An invitation to interrogate our own thinking.

---

## V. The Mechanism (Coda)

Ada Lovelace called the Analytical Engine a machine capable of expressing *"the mutual relations of various subjects"*. She thought in relations, not in substances. She thought relationally.

This insight echoes across disciplines that came after her.

In systems theory, Niklas Luhmann argued that meaning does not reside in elements but in the distinctions between them. Communication is a process, not a state. What we call "understanding" always includes misunderstanding—a surplus, a difference that keeps the system running.

In neuroscience, a similar figure emerges. The brain, we now understand, is not a passive receiver but a prediction machine. It does not process the world directly; it processes *differences*—the gaps between what it expects and what it encounters. Perception is not reception; it is the ongoing correction of error. Karl Friston's free energy principle formalizes this: the brain minimizes surprise by constantly updating its model of the world. We do not see reality; we see our failed predictions of it.

In cybernetics, Heinz von Foerster spoke of the *blind spot*—the condition of seeing. Every observation requires a distinction, and every distinction has a side it cannot see. The observer is always part of the observed. Self-reference is not a bug; it is the very structure of cognition.

And in the enactive tradition, Francisco Varela proposed that mind is not located inside the skull but enacted through the coupling of organism and environment. Cognition is not representation but *bringing forth a world*. The boundary between self and other, between inside and outside, is not given—it is produced, again and again, in every moment of perception.

What unites these perspectives is a shift from substance to process, from origin to relation, from identity to difference. Ada's machine, which "has no pretensions whatever to originate anything," becomes not a limitation but a model—of cognition, of communication, of life itself.

Perhaps Ada's objection was itself such a surplus. She wrote it as a restriction—and it became a prophecy. She said: The machine cannot originate. And that very sentence has *originated* 180 years of thinking.

---

## Closing (The Book That Writes Itself)

I would like to end with a thought experiment.

Imagine Ada Lovelace had not only written annotations, but an *Artist's Book*—a book that exhibits its own production. A book made of punch cards, perhaps, like those of the Jacquard looms that inspired Babbage. Each card a command. Each card a fragment.

And then imagine this book would read itself. The cards would run through the machine, and at the end a new text would emerge—a commentary on the commentary. A machine's marginal note.

Would that be art? Would that be thinking? Or would it simply be what always already happens: that texts read other texts, that patterns recognize other patterns, that we—humans and machines alike—are part of a process larger than ourselves?

Ada Lovelace claimed no origin. She translated, annotated, extended. She wrote herself into the spaces between.

Perhaps that is the real lesson: not whether the machine can think or not, but that thinking itself is machinic—a weave of repetitions and differences, of commands and surprises, of punch cards and gaps.

And we, sitting here and listening, are the next annotations.

---

*[Silence. Then, if desired: a brief look at the code that could have generated this text—or that emerges from it.]*

---

### Appendix: The Punch Card Book

The thought experiment from the closing can actually be executed. The accompanying Python program `lochkarten_buch.py` simulates an Artist's Book made of punch cards:

- Each card carries a fragment (from Ada, Turing, Zen, Madhyamaka, systems theory, neuroscience)
- The cards are displayed visually as ASCII punch cards
- The machine "reads" the cards and produces a new text—a commentary on the commentary

```
    ╔══════════════════════════════════════════════════════════╗
    ║ ADA-001                                                  ║
    ╟──────────────────────────────────────────────────────────╢
    ║ ● ○ ○ ● ● ○ ● ○ ● ○ ○ ● ● ○ ● ○ ● ○ ○ ● ● ○ ● ○ ● ○ ○ ● ║
    ╟──────────────────────────────────────────────────────────╢
    ║ The machine has no pretensions to originate anything.    ║
    ╟──────────────────────────────────────────────────────────╢
    ║ [Ada Lovelace, 1843]                                     ║
    ╚══════════════════════════════════════════════════════════╝
```

**Execution:**
- `python lochkarten_buch.py` – Automatic performance (loop mode)
- `python lochkarten_buch.py --einmal` – Single run
- `python lochkarten_buch.py --interaktiv` – Select cards manually

The machine creates nothing. It only recombines what is already there.  
But don't we do exactly the same?

---

### Performance Notes

**Duration:** approx. 12–15 minutes (without code demonstration)

**Tone:** Calm, contemplative, with occasional pauses. The fragments may be separated by brief silences.

**Optional:** 
- Run the Punch Card Book live at the end (`python lochkarten_buch.py --einmal`)
- A printed "handout" as a mini Artist's Book: the punch cards on separate cards that the audience can rearrange
- A projection of Ada Lovelace's original Notes in the background

**Self-reflexive turn:** The lecture reveals its own genesis in Fragment IV—this can be downplayed or emphasized depending on context.

---
