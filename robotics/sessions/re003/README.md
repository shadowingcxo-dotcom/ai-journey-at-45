# RE003 · Checking a turn with feedback

The assistant prepared a [browser simulation](index.html) with a target angle and a simulated actual angle. The learner sent the same left-turn command twice and changed whether the simulated motion was blocked.

| Run | Target angle | Simulated actual angle | Difference |
|---|---:|---:|---:|
| Unblocked | −90° | −90° | 0° |
| Blocked | −90° | −45° | 45° |

The target is the angle requested by the controller. Feedback is information returned about the current state. Compare the reported angle with the target to determine whether the turn completed. The page simulated both outcomes; the session did not use a physical actuator or angle sensor.
