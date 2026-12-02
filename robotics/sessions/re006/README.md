# RE006 · Servo power, communication, and motor IDs

In the SO-101 reference setup, the computer communicates with a controller over USB. The controller connects to the servos via a motor bus, with an external supply providing servo power. A detected USB controller confirms that the host can see the controller. Check the motor power and bus separately if the servo fails to respond.

With power confirmed, a read-only ping to a specific motor ID checks whether that servo replies. In the example, a request sent to motor 2 may receive a reply from motor 2 even when the intended motor was 1. The learner correctly prioritized checking the software-to-motor mapping when the shoulder moved in response to an intended gripper command.

The reference setup assigns motor ID 1 to shoulder pan and motor ID 6 to the gripper. We discussed hypothetical faults while reading the official documentation and did not connect or test hardware. [LeRobot SO-101 guide](https://huggingface.co/docs/lerobot/main/en/so101#2-set-the-motors-ids-and-baudrates)
