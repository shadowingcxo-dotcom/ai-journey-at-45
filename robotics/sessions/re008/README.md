# RE008 · 舵机能转多远？

[Robotics Exploration](../../README.md) · [Progress](../../PROGRESS.md)

## Checking servo limits before sending commands

With a simulated left limit of 45°, the learner accepted 45° and rejected 46°. The software validates the requested target before sending it to the servo.

The example treats the configured limit as inclusive. A real assembly needs a safe margin from its physical stops.
