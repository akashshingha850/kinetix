---
name: kinetix-step
description: Advance Kinetix acquisition by exactly one item of docs/acquisition/todo.md - pick the next item the step gates allow, fix its pass criterion before working, do it, check it, record it, stop. Use when the user says next step, next task, continue, what's next, or /kinetix-step. Pass `status` to only report, or an item's text to choose it.
---

# One Kinetix step

Do one item, prove it, write it down, stop. CLAUDE.md, `docs/roadmap.md` and `docs/methodology.md` stay in force; this skill only sets the
order of work. Argument: none = the next item; `status` = steps 1–2 only, change nothing; item text = that item, gates still apply.

## 1. Read the state

Read `docs/acquisition/todo.md`. Run `git status -sb`: if the branch is not `acquisition`, or uncommitted changes touch the same files as the
item, say so and stop. If the `Where we are` table disagrees with the checkboxes, fix the table first and say so.

## 2. Pick one item

Take the first open entry of `Next up`, then refill that list from the earliest unfinished step (3–5 entries).

Gates. If one blocks the item, report what would unblock it and stop:
- **Step order:** no item of a step while an earlier step has open items. Stop rather than jump ahead.
- **Flight gate:** no new T2/T3 work for the object paper until methodology.md §5 is green.
- **Scene gate:** one scene gives a testbed result. No ranking or claim leaves S4 before S5 has run.
- **Parked:** the room track and housekeeping run only when the user names them.

Classify the item:

| Kind | What the run does |
|---|---|
| build | code + test |
| experiment | run with the criterion fixed first; report the numbers |
| decision (both areas, or a review) | lay out the options, evidence and a recommendation, then **stop and ask**. Never write a decision as made |
| reconstruction-owned | blocked. The reconstruction area: do not edit `reconstruction/` or `docs/reconstruction/todo.md`; report it and stop |
| outward (PR, push, release, anything the reconstruction area will see) | prepare it, then ask before doing it |

If the user says to skip a blocked item, take the next open item of the same step.

## 3. Fix the pass criterion before working

Read only what the item needs: its roadmap row, its V-level in methodology.md, the code it touches. Then state:

```
Item:      <text from the todo>
Kind:      build | experiment | decision | outward
Done when: <one checkable line per condition>
Touches:   <files> (shared path? kinetix/, data-format, interfaces, publication-plan, deps, docker: own PR)
Cost:      <minutes; GPU or sim?>
```

- Copy the criterion from the roadmap or methodology. If none exists, propose one and get it agreed before running.
- Never change a threshold after seeing a result. That is a decision for the user, with the reason written down.
- Anything fitted or tuned on bench cells is checked on cells it did not see (hold out a seed while there is one scene), measured once.
- Ask before starting if it runs longer than 10 minutes, needs the GPU or sim, or touches a shared path. Otherwise carry on.
- Anything unclear that changes the result: ask now. Do not guess and mark it later.

## 4. Do it

The smallest change that meets `Done when`. Nothing from a later item, even if it looks easy. On a sim run, follow the CLAUDE.md checks
(`nvidia-smi` on workstation B, a fresh sim per capture).

## 5. Check it

Run the tests for the code touched, plus the check named in `Done when`. Go through the criterion line by line, measured value against
threshold:

| Result | Action |
|---|---|
| every line passes | done |
| some lines pass | leave it open; add each gap as a new open item in the same step |
| a check fails | report the numbers. Fix it at this level, never by compensating in a later step (methodology.md §4) |
| not run | say so. It is not done |

Note how many scenes and seeds stand behind any number.

## 6. Record it

- `docs/acquisition/todo.md`: tick the item only if every line passed; update `Where we are` and `Next up`.
- `docs/acquisition/log.md`: add the dated entry with the numbers, run IDs and reading. The checklist holds no numbers that only live there.
- If a V-level changed, update its status in methodology.md. A new decision (docs/decisions.md) or changed claim goes through the user first.
- Do not commit or push unless asked.

## 7. Stop

Report in four lines at most: the item, pass/fail with the numbers, what changed, the next item. Do not start the next item in the same run.
