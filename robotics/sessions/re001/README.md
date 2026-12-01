# RE001 · 机器人怎么看、怎么动？

状态：已准备，待主动启动。

拿一段 SO-101 机械臂抓放示范，分清 **observation**（机器人可用的观测）、**action**（动作数据）和 **policy**（从观测产生动作的策略）。用现有电脑和浏览器即可。

1. 打开 [LeRobot Dataset Visualizer 的示范 0](https://huggingface.co/spaces/lerobot/visualize_dataset?path=/lerobot/svla_so101_pickplace/episode_0)。播放并找到机械臂接近、夹住和放下物体的时刻。
2. 暂停在夹取附近。对照两个视角、时间轴上的 `observation.state` 和 `action` 曲线。挑一个时刻，说明哪个数据描述机器人当时的状态，哪个数据描述给它的动作。
3. 想象同一任务但物体换了位置。说出策略需要看到什么，并挑一个下一次想验证的问题。这里展示的是已录制的示范；策略训练和真实机器人验证是后续实验。

这次只需记下一个时间点、一条观察和一个待验证的问题。若可视化页面无法播放，先用 [数据表](https://huggingface.co/datasets/lerobot/svla_so101_pickplace/viewer) 对照字段和时间戳，并如实记下画面部分尚未验证。
