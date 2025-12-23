# car_nav2

> 基于[https://github.com/2024828/car_nav2#](https://github.com/2024828/car_nav2#)代码改动而来（添加自己的小车和世界模型）--无人机动平台作业

使用 ROS2 Jazzy 和 Gazebo Harmonic 进行机器人小车的自主导航仿真。

本项目基于 BME MOGI - ROS 课程，移除了相机部分，保留了建图和导航功能。如需进一步学习，请参考 https://github.com/MOGI-ROS。

本项目仅供个人学习使用。如有侵犯版权，请联系我们删除。

您需要执行以下操作：

1. 运行以下命令将 car_nav2 仓库克隆到本地：

   ```bash
   git clone https://github.com/2024828/car_nav2.git
   ```
2. 如果使用默认的场景home.sdf 需要下载Gazebo模型，并且需要设置环境变量。该文件使用了一些 Gazebo 模型，您可以从以下链接下载：https://drive.google.com/file/d/1tcfoLFReEW1XNHPUAeLpIz2iZXqQBvo_/view 。

如果您想了解更多关于 Gazebo 模型的信息，请访问：https://github.com/MOGI-ROS/Week-3-4-Gazebo-basics。

确保让 Gazebo 知道模型的位置，运行：

    ``bash     export GZ_SIM_RESOURCE_PATH=~/gazebo_models     ``

3. 构建软件包并运行：

   ```bash
   colcon build
   . install/setup.bash
   ros2 launch car_nav2 spawn_robot.launch.py world:=custom_world.sdf
   ```

打开一个新终端并运行：

```bash
    export GZ_SIM_RESOURCE_PATH=~/gazebo_models
    . install/setup.bash
    ros2 launch car_nav2 navigation_with_slam.launch.py
```

您可以使用 RViz2 工具栏中的 `2D goal pose` 来控制机器人的移动和建图。机器人会自动规划路径。

您也可以点击 rviz2 上的 `+` 添加 `NAV2 Goal` 工具。然后，点击 Nav2 插件下的 `Waypoint/NavThrough Poses Mode`。您可以使用 `Nav2 Goal` 依次设置多个航点。点击底部的 `StartWaypoint Following`，即可开始航点导航，机器人将按顺序移动到预设的目标位置。
