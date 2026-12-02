# RE005 · Testing a position tolerance and a deadline

The assistant supplied [the Python example](check_turn.py) and ran its checks. The learner independently identified the first arrival at 0.5 seconds, with a position of 89° for a 90° target. The learner then inspected the comparison in the code and predicted the inclusive limits correctly.

| Reading for a 90° target | Result with a 2° tolerance and a 1 s deadline |
|---|---|
| 0.5 s, 89° | Reached |
| 0.5 s, 88° | Reached |
| 1.00 s, 88° | Reached |
| 1.00 s, 87° | Timed out |
| 1.01 s, 88° | Timed out |

The simulator takes timestamped readings. A reading at the deadline can still count as arrival if it is within tolerance. Readings after the deadline time out. If the supplied readings end before the deadline and the target has not been reached, it reports that it is waiting for feedback.
