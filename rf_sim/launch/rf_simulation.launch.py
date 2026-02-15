from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # Launch arguments
    world_file_arg = DeclareLaunchArgument(
        'world_file',
        default_value='/root/ros2_ws/rf_sim/worlds/two_points.world',
        description='Path to the world file'
    )
    
    use_sim_time_arg = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation time'
    )
    
    # Get launch configurations
    world_file = LaunchConfiguration('world_file')
    use_sim_time = LaunchConfiguration('use_sim_time')
    
    # 1. Launch Gazebo with the world file
    gazebo = ExecuteProcess(
        cmd=['gz', 'sim', '-r', world_file],
        output='screen',
        shell=False
    )
    
    # 2. Bridge for emitter pose
    bridge_emitter_pose = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='bridge_emitter_pose',
        arguments=[
            '/model/emitter/pose@geometry_msgs/msg/PoseStamped[gz.msgs.Pose'
        ],
        output='screen',
        parameters=[{'use_sim_time': use_sim_time}]
    )
    
    # 3. Bridge for observer pose
    bridge_observer_pose = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='bridge_observer_pose',
        arguments=[
            '/model/observer/pose@geometry_msgs/msg/PoseStamped[gz.msgs.Pose'
        ],
        output='screen',
        parameters=[{'use_sim_time': use_sim_time}]
    )
    
    # 4. Clock bridge (important for sim time synchronization!)
    bridge_clock = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='bridge_clock',
        arguments=['/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock'],
        output='screen'
    )
    
    # 5. RF simulation node
    rf_sim_node = Node(
        package='rf_sim',
        executable='rf_node',
        name='rf_sim_node',
        output='screen',
        parameters=[
            {'use_sim_time': use_sim_time},
            #{'tx_sample_rate': 10e6},
            #{'rx_sample_rate': 10e6},
            #{'tx_center_freq': 1e6},
            #{'rx_center_freq': 1e6},
        ]
    )
    
    return LaunchDescription([
        world_file_arg,
        use_sim_time_arg,
        gazebo,
        bridge_clock,
        bridge_emitter_pose,
        bridge_observer_pose,
        rf_sim_node,
    ])
