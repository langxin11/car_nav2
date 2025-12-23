"""
world.launch.py
描述: 启动 Gazebo (ros_gz_sim) 世界的 launch 文件。
功能: 将包内 `worlds` 目录加入 `GZ_SIM_RESOURCE_PATH`，并调用 ros_gz_sim 的启动入口加载指定世界文件。

参数:
    - `world`: 要加载的世界文件名（位于 `src/worlds`，默认: `home.sdf`）。

使用说明:
    - 使用默认世界（home.sdf）：
            ros2 launch car_nav2 spawn_robot.launch.py

    - 指定其它 world 文件（例如 `model.sdf` 或 自定义 `scene.sdf`）：
            ros2 launch car_nav2 spawn_robot.launch.py world:=model.sdf

    - 如果直接调用 `world.launch.py`：
            ros2 launch car_nav2 world.launch.py world:=your_world.sdf

注意:
    - 要加载的 world 文件应放在 `src/worlds` 目录下，且 `GZ_SIM_RESOURCE_PATH` 会在运行时包含该目录，
        以便 `ros_gz_sim` 能找到资源。
"""

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution, TextSubstitution


def generate_launch_description():

    # Declare the world file argument
    world_arg = DeclareLaunchArgument(
        'world', default_value='home.sdf',
        description='Name of the Gazebo world file to load'
    )

    # Get package directories
    pkg_car_nav2 = get_package_share_directory('car_nav2')
    pkg_ros_gz_sim = get_package_share_directory('ros_gz_sim')

    # Update GZ_SIM_RESOURCE_PATH with the path to worlds folder
    gazebo_models_path = os.path.join(pkg_car_nav2, 'worlds')
    os.environ["GZ_SIM_RESOURCE_PATH"] += os.pathsep + gazebo_models_path

    # Include Gazebo launch file
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ros_gz_sim, 'launch', 'gz_sim.launch.py'),
        ),
        launch_arguments={
            'gz_args': [PathJoinSubstitution([
                pkg_car_nav2,
                'worlds',
                LaunchConfiguration('world')
            ]),
            TextSubstitution(text=' -r -v -v1')],
            'on_exit_shutdown': 'true'
        }.items()
    )

    # Create launch description
    launchDescriptionObject = LaunchDescription()

    # Add actions
    launchDescriptionObject.add_action(world_arg)
    launchDescriptionObject.add_action(gazebo_launch)

    return launchDescriptionObject