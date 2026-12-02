# RE004 · Writing a target and reading a servo position

[LeRobot motor documentation](https://huggingface.co/docs/lerobot/main/en/api/motors) connects the browser exercise to an STS3215 serial-bus servo, a motor used in the SO-101. [SO-101 reference](https://huggingface.co/docs/lerobot/main/en/so101)

| Operation | What it means |
|---|---|
| Write `Goal_Position` | Send the position the servo should move toward. |
| Read `Present_Position` | Ask the servo for its measured current position. |

First identify which of these operations provides feedback. Then inspect the official example, which reads the starting position and requests a small move in raw motor steps. Those steps differ from the degrees used in the RE003 browser simulation. This session starts with documentation, and hardware work remains optional.

## What we learned

The learner identified the current position as the feedback to compare with the goal. With a 90° target, 2° tolerance, and a one-second deadline, an 89° reading at half a second counts as arrival. A 60° reading at the deadline means the wait timed out. A timeout ends the program's wait; the actuator's subsequent behavior depends on its control settings and any further command.
