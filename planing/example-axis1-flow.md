# Example: Axis 1 Mini Flow

This example shows a deterministic mini-flow for Axis 1 only.

## Node List (Conceptual)
1. start_a1 (start)
2. q1_a1 (question)
3. q2_a1 (question)
4. d1_a1_last2 (decision)
5. r1_a1_internal (reflection)
6. r2_a1_external (reflection)
7. b1_to_axis2 (bridge)

## Example Questions and Signals
- q1_a1 has 4 options.
  - option A -> signal axis1:internal -> q2_a1
  - option B -> signal axis1:external -> q2_a1
  - option C -> signal axis1:internal -> q2_a1
  - option D -> signal axis1:external -> q2_a1

- q2_a1 has 4 options.
  - option A -> signal axis1:internal -> d1_a1_last2
  - option B -> signal axis1:external -> d1_a1_last2
  - option C -> signal axis1:internal -> d1_a1_last2
  - option D -> signal axis1:external -> d1_a1_last2

## Decision Logic
Decision node d1_a1_last2 reads the last two axis1 signals.

Routing policy:
- If both are axis1:internal, go to r1_a1_internal.
- Otherwise, go to r2_a1_external.

This guarantees one and only one next node.

## Reflection Outcomes
- r1_a1_internal text focus: Identify a deeper lever of agency and one precise next action.
- r2_a1_external text focus: Acknowledge constraints, then identify one controllable move for tomorrow.

Both reflection nodes route to b1_to_axis2.

## Bridge
b1_to_axis2 introduces Axis 2 and carries forward prior signals for later summary.

## Why This Example Matters
It demonstrates deterministic routing, subtle reflection framing, and clean transition to the next axis.
