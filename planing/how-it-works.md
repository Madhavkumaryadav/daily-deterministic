# How It Works

## End-to-End Workflow
1. Define axis intent.
2. Draft nuanced questions.
3. Create options and attach signals.
4. Build deterministic question transitions.
5. Add decision node logic.
6. Add reflection nodes based on detected lean.
7. Add bridge node to next axis.
8. Add summary and end path.
9. Validate determinism and coverage.

## Step Details

### 1) Define Axis Intent
Document what the axis measures behaviorally and linguistically.
Example for Axis 1: attribution style under real work constraints.

### 2) Draft Nuanced Questions
- Write non-judgmental prompts.
- Avoid obvious right/wrong wording.
- Use realistic workplace scenarios.

### 3) Attach Signals
For each option, attach exactly one signal value for that axis.
Example:
- axis1:internal
- axis1:external

### 4) Build Question Flow
Each option must point to one next question node. No multi-target options.

### 5) Decision Node Logic
Use recent signal history to determine lean.
Example policy for Axis 1:
- Evaluate last two axis1 signals.
- If internal count >= 1 and external count = 0, route internal reflection.
- Else route external reflection.

### 6) Reflection Nodes
- Internal lean reflection: deepen agency and intentional action.
- External lean reflection: gently reframe controllable choices.

### 7) Bridge Node
Transition explicitly to the next axis and reset prompt context while preserving state.

### 8) Summary and End
Summarize key insights and close the session with one next-day commitment.

### 9) Validation Checklist
- Every node id is unique.
- Every option points to a valid target node.
- Every decision has complete and non-overlapping routing rules.
- Every valid state resolves to exactly one next node.
- Required node types are present.

## How State Tracking Works
State is stored as signal history as the user answers.
At decision nodes, routing_rules evaluate this history to select exactly one next node.

Simple example state after two answers:
- signals: [axis1:internal, axis1:external]

The decision node reads this sequence and applies predefined rules.
