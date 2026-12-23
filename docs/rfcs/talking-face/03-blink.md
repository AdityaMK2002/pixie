# RFC 03: Blinking animation on all 4 faces.

| | |
|---|---|
| **Branch** | `talking-face` |
| **Author** | Kamal Aditya Madakasira |
| **Status** | Done |
| **Date** | 23-12-2026 |

## 1. What are we doing?

This branch is attempting to connect to the screen attached to the Raspberry Pi (the face of the robot), for now on the Macbook screen. This RFC is trying to build up on all the 4 faces used earlier, by adding blinking animation to them. 

## 2. Why?

Pixie needs animations like blink, mouth moving, talking etc to make it it look life-like.

## 3. What does "done" look like?

- [x] All four faces blink every few seconds
- [x] The blink looks smooth
- [x] Switching faces with keys 1 to 4 doesn't interrupt the blinking

## 4. How will we do it?

Add an animation file in face/blink.py. A timer starts a blink every few seconds. The eyes squash and reopen in about 170 ms.

## 5. What could go wrong?

The speed of blinking may not look realistic. Squashing the eyes may look less natural than real eyelids.

## 6. Result

The eyes squash using an openness value, it blinks every 3 seconds, and randomness is left for later.