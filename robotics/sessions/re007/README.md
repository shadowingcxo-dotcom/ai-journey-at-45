# RE007 · 装好以后，哪里算正前方？

[Robotics Exploration](../../README.md) · [Progress](../../PROGRESS.md)

## Finding the servo's neutral position

In a simulated example, straight ahead corresponded to a raw reading of 200. The learner calculated that 220 was 20 raw units from neutral and chose to command the absolute position 200 to return to neutral. Calibration establishes the reference used by later commands.

The readings were illustrative. Raw units are distinct from degrees. Store a calibration for the mounted assembly and revisit it if the geometry changes.

[LeRobot SO-101 documentation](https://huggingface.co/docs/lerobot/main/en/so101)
