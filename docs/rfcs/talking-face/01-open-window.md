# RFC 01: Open an empty window

| | |
|---|---|
| **Branch** | `talking-face` |
| **Author** | Kamal Aditya Madakasira |
| **Status** | Approved |
| **Date** | 22-12-2026 |

## 1. What are we doing?

This branch is attempting to connect to the screen attached to the Raspberry Pi (the face of the robot). This RFC is trying to open that empty screen so that we can code the faces using pygame later. For now, we will be opening the screen only on the coding device, MacBook.

## 2. Why?

This gives Pixie a face to begin.

## 3. What does "done" look like?

- [ ] Running this function allows to see an empty window of size 1280X720 open and then close 

## 4. How will we do it?

We will install pygame, and write a simple function program to open and close the window, add pygame to the requirements.txt. The function will be written to face/window.py.


## 5. What could go wrong?

pygame may fail to install on a very new Python version.

## 6. Result

Fill in after it's built: what I did, what changed from the plan, what I learned.
