# Process Definition

## What This Process Is
This process is a deterministic reflection-tree design method for end-of-day employee reflection.
It structures behavior reflection across three axes:
- Axis 1: Locus (Victim <-> Victor)
- Axis 2: Orientation (Contribution <-> Entitlement)
- Axis 3: Radius (Self-centrism <-> Altrucentrism)

Each user response maps to exactly one next node. No probabilistic routing is allowed.

## Core Constraints
- No AI at runtime.
- Deterministic flow only.
- Static logic tree represented as data.
- Signal-based state tracking (for example: axis1:internal, axis2:contribution).

## Required Node Types
- start
- question
- decision
- reflection
- bridge
- summary
- end

## Core Objects
- Node: A typed unit in the tree with text and transitions.
- Option: A response choice that points to one target node.
- Signal: A state marker attached to answers and used for routing.
- Routing Rule: Decision logic that selects exactly one next node from prior signals.

## Definition of Determinism
The tree is deterministic when:
1. Every option has one target node.
2. Decision conditions are mutually exclusive.
3. Decision conditions are collectively exhaustive for valid states.
4. Runtime evaluation cannot return more than one next node.
