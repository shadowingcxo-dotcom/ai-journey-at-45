# RE009 · 机器人怎样平滑地转头？

[Robotics Exploration](../../README.md) · [Progress](../../PROGRESS.md)

## Choosing a smooth head-turn motion

For a companion robot, the learner wanted both a prompt response and a comfortable motion. Given the same target and duration, they chose a gradual start and stop. A slower start and finish require a faster middle if total time stays fixed.

Compare candidate motion profiles in software. Relax the duration if the peak speed would be excessive.
