# RFC 02: Draw the faces: Idle, listening, thinking and talking

| | |
|---|---|
| **Branch** | `talking-face` |
| **Author** | Kamal Aditya Madakasira |
| **Status** | Approved |
| **Date** | 22-12-2026 |

## 1. What are we doing?

This branch is attempting to connect to the screen attached to the Raspberry Pi (the face of the robot). This RFC is trying to build up on the open window in pygame by drawing the 4 faces. On the MacBook for now.
![Idle Face](images/02-Idle.svg) Idle

![Listening Face](images/02-Listening.svg) Listening

![Thinking Face](images/02-Thinking.svg) Thinking

![Talking Face](images/02-Talking.svg) Talking

## 2. Why?

Pixie needs to display different faces in different stages while listening and responding to the user.

## 3. What does "done" look like?

- [x] `python -m face.window` opens the window with the Idle face
- [x] Keys 1 to 4 switch between Idle, Listening, Thinking and Talking
- [x] Each face matches its design above

## 4. How will we do it?

Continue on pygame to draw all the 4 faces inside face/draw_face.py.


## 5. What could go wrong?

The exact shapes may not be recreate-able in pygame.

## 6. Result

Curves drawn by stamping circles, and line ends are rounded rather than flat as in the design. All the 4 faces complete.
