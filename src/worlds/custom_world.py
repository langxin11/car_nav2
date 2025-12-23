"""
custom_world.py
描述: 随机生成 Gazebo 仿真世界的 Python 脚本。
功能: 创建一个包含围墙、随机分布的方块和圆柱障碍物的 SDF 世界文件，适用于机器人导航和 SLAM 测试。

使用方法:
  1. 调整下方 "配置区域" 中的参数（地图大小、障碍物数量等）
  2. 运行脚本生成 SDF 文件：
      python3 custom_world.py
  3. 生成的 custom_world.sdf 可直接用于 ros2 launch：
      ros2 launch car_nav2 spawn_robot.launch.py world:=custom_world.sdf

注意:
  - 生成的世界包含必需的 Gazebo 系统插件，确保与 ROS2 正常集成
  - 世界名称固定为 'empty'，与其他默认世界保持一致
  - 障碍物在地图中心区域随机分布，避免与围墙重叠
"""

import random

# ================= 配置区域 (在这里调整大小和密度) =================
FILENAME = "custom_world.sdf"
MAP_SIZE = 20.0         # 地图边长 (米)，例如改为 30 或 50
WALL_HEIGHT = 3.0       # 围墙高度 (米)，防止无人机飞出去
NUM_BOXES = 10          # 方块数量 (密度调节)
NUM_CYLINDERS = 10      # 圆柱数量 (密度调节)
# ===============================================================

def get_sdf_header():
    return """<?xml version='1.0'?>
<sdf version='1.7'>
  <world name='empty'>
    <!-- Gazebo 系统插件 - 必需用于 ROS2 集成 -->
    <plugin name='gz::sim::systems::Physics' filename='gz-sim-physics-system'/>
    <plugin name='gz::sim::systems::UserCommands' filename='gz-sim-user-commands-system'/>
    <plugin name='gz::sim::systems::SceneBroadcaster' filename='gz-sim-scene-broadcaster-system'/>
    <plugin name='gz::sim::systems::Contact' filename='gz-sim-contact-system'/>
    <plugin name='gz::sim::systems::Sensors' filename='gz-sim-sensors-system'>
      <render_engine>ogre2</render_engine>
    </plugin>
    <plugin name='gz::sim::systems::Imu' filename='gz-sim-imu-system'/>

    <light name='sun' type='directional'>
      <cast_shadows>1</cast_shadows>
      <pose>0 0 10 0 -0 0</pose>
      <diffuse>0.8 0.8 0.8 1</diffuse>
      <specular>0.2 0.2 0.2 1</specular>
      <attenuation>
        <range>1000</range>
        <constant>0.9</constant>
        <linear>0.01</linear>
        <quadratic>0.001</quadratic>
      </attenuation>
      <direction>-0.5 0.1 -0.9</direction>
    </light>
    <model name='ground_plane'>
      <static>1</static>
      <link name='link'>
        <collision name='collision'>
          <geometry>
            <plane>
              <normal>0 0 1</normal>
              <size>100 100</size>
            </plane>
          </geometry>
          <surface>
            <friction>
              <ode>
                <mu>100</mu>
                <mu2>50</mu2>
              </ode>
            </friction>
          </surface>
        </collision>
        <visual name='visual'>
          <geometry>
            <plane>
              <normal>0 0 1</normal>
              <size>100 100</size>
            </plane>
          </geometry>
          <material>
            <script>
              <uri>file://media/materials/scripts/gazebo.material</uri>
              <name>Gazebo/Grey</name>
            </script>
          </material>
        </visual>
      </link>
    </model>
    <gravity>0 0 -9.8</gravity>
"""

def get_walls(size, height):
    half_size = size / 2.0
    half_height = height / 2.0
    # 围墙逻辑：位置偏移 = 边长的一半
    return f"""
    <model name='perimeter_walls'>
      <static>1</static>
      <link name='wall_north'>
        <pose>0 {half_size} {half_height} 0 0 0</pose>
        <collision name='c1'><geometry><box><size>{size} 0.2 {height}</size></box></geometry></collision>
        <visual name='v1'><geometry><box><size>{size} 0.2 {height}</size></box></geometry>
        <material><script><uri>file://media/materials/scripts/gazebo.material</uri><name>Gazebo/Bricks</name></script></material></visual>
      </link>
      <link name='wall_south'>
        <pose>0 {-half_size} {half_height} 0 0 0</pose>
        <collision name='c2'><geometry><box><size>{size} 0.2 {height}</size></box></geometry></collision>
        <visual name='v2'><geometry><box><size>{size} 0.2 {height}</size></box></geometry>
        <material><script><uri>file://media/materials/scripts/gazebo.material</uri><name>Gazebo/Bricks</name></script></material></visual>
      </link>
      <link name='wall_east'>
        <pose>{half_size} 0 {half_height} 0 0 0</pose>
        <collision name='c3'><geometry><box><size>0.2 {size} {height}</size></box></geometry></collision>
        <visual name='v3'><geometry><box><size>0.2 {size} {height}</size></box></geometry>
        <material><script><uri>file://media/materials/scripts/gazebo.material</uri><name>Gazebo/Bricks</name></script></material></visual>
      </link>
      <link name='wall_west'>
        <pose>{-half_size} 0 {half_height} 0 0 0</pose>
        <collision name='c4'><geometry><box><size>0.2 {size} {height}</size></box></geometry></collision>
        <visual name='v4'><geometry><box><size>0.2 {size} {height}</size></box></geometry>
        <material><script><uri>file://media/materials/scripts/gazebo.material</uri><name>Gazebo/Bricks</name></script></material></visual>
      </link>
    </model>
    """

def get_random_obstacles(map_size, num_boxes, num_cylinders):
    obstacles = ""
    safe_margin = map_size / 2.0 - 1.0 # 留出1米边距，防止生成在墙里
    
    # 生成方块
    for i in range(num_boxes):
        x = random.uniform(-safe_margin, safe_margin)
        y = random.uniform(-safe_margin, safe_margin)
        obstacles += f"""
    <model name='box_{i}'>
      <pose>{x} {y} 0.5 0 0 0</pose>
      <static>1</static> <link name='link'>
        <collision name='collision'><geometry><box><size>1 1 1</size></box></geometry></collision>
        <visual name='visual'>
          <geometry><box><size>1 1 1</size></box></geometry>
          <material><script><name>Gazebo/White</name><uri>file://media/materials/scripts/gazebo.material</uri></script></material>
        </visual>
      </link>
    </model>"""

    # 生成圆柱
    for i in range(num_cylinders):
        x = random.uniform(-safe_margin, safe_margin)
        y = random.uniform(-safe_margin, safe_margin)
        obstacles += f"""
    <model name='cylinder_{i}'>
      <pose>{x} {y} 0.5 0 0 0</pose>
      <static>1</static>
      <link name='link'>
        <collision name='collision'><geometry><cylinder><radius>0.5</radius><length>1</length></cylinder></geometry></collision>
        <visual name='visual'>
          <geometry><cylinder><radius>0.5</radius><length>1</length></cylinder></geometry>
          <material><script><name>Gazebo/Black</name><uri>file://media/materials/scripts/gazebo.material</uri></script></material>
        </visual>
      </link>
    </model>"""
    return obstacles

# 主程序
with open(FILENAME, "w") as f:
    f.write(get_sdf_header())
    f.write(get_walls(MAP_SIZE, WALL_HEIGHT))
    f.write(get_random_obstacles(MAP_SIZE, NUM_BOXES, NUM_CYLINDERS))
    f.write("\n  </world>\n</sdf>")

print(f"成功生成地图文件: {FILENAME}")
print(f"地图尺寸: {MAP_SIZE}x{MAP_SIZE}米, 障碍物数量: {NUM_BOXES + NUM_CYLINDERS}")