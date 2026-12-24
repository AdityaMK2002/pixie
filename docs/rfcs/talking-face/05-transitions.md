# RFC 05: Adding transitions between faces

| | |
|---|---|
| **Branch** | `talking-face` |
| **Author** | Kamal Aditya Madakasira |
| **Status** | Draft |
| **Date** | 24-12-2026 |

## 1. What are we doing?

Adding smooth transitions between all 4 faces.

## 2. Why?

Pixie needs to transition smoothly between all the 4 phases.

## 3. What does "done" look like?

- [ ] Clicking buttons 1-4 smoothly transitions along the 4 faces. 

## 4. How will we do it?

Add face/transition.py, and create smooth lerps.

## 5. What could go wrong?

Mouth cannot directly go from curve to dot, etc.

## 6. Result

