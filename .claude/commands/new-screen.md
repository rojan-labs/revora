---
description: Build a screen with all its states, tests, screenshots and a bundle check
argument-hint: <the screen and who it is for>
---

Build this screen: $ARGUMENTS

Run the `design-eng` skill first, then use the `frontend-screen` skill and follow it step by step. Fill in the states table before writing code. Delegate the implementation to the `frontend-engineer` agent, then have `design-reviewer` review the result with screenshots at 320, 390, 768 and 1440 in light and dark. Fix every `must fix` and run the reviewer again. Finish with `/check`, including the build and size check.
