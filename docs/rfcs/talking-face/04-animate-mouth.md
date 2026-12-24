# RFC 04: Animate the mouth

| | |
|---|---|
| **Branch** | `talking-face` |
| **Author** | Kamal Aditya Madakasira |
| **Status** | Done |
| **Date** | 24-12-2026 |

## 1. What are we doing?

Continuing from the earlier animation of the eyes blinking, to now animating the mouth.

## 2. Why?

This makes Pixie look like it's talking.

## 3. What does "done" look like?

- [x] The mouth opens and closes like talking while the eyes keep blinking. 
- [x] The other faces don't move their mouths.
- [x] On key 4, the mouth opens and closes like talking while the eyes keep blinking

## 4. How will we do it?

A new face/mouth.py, much like blink.py. Every 100 to 150 ms it picks a random height and eases towards it. 

## 5. What could go wrong?

It may look jittery or robotic. The rounded corners may also look odd when the mouth is very small.

## 6. Result

Talking face works.