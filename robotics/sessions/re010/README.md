# RE010 · 机器人怎么听出声音从哪边来？

[Robotics Exploration](../../README.md) · [Progress](../../PROGRESS.md)

## Estimating sound direction with two microphones

The learner used the arrival order of the same simulated clap to infer left versus right. When the arrival times matched, they chose to keep the current heading and recognized that a sound could come from the front or from behind.

This was a reasoning exercise with synchronized microphone readings in a quiet-room example. A future experiment could use synthetic stereo audio. No hardware or actual microphone measurements were used.

[STMicroelectronics sound source localization manual](https://www.st.com/resource/en/user_manual/um2212-getting-started-with-acousticsl-realtime-sound-source-localization-middleware-stmicroelectronics.pdf)
