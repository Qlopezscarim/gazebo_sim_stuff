#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from rclpy.qos import QoSProfile, ReliabilityPolicy

class RFSimNode(Node):
    def __init__(self):
        super().__init__('rf_sim_node')
        

	#It should be noted this is being called from the launch file, if not using the launch file we need this
        # CRITICAL: Use sim time
        #self.declare_parameter('use_sim_time', True)
        
        # QoS profile for reliable communication
        qos = QoSProfile(depth=10, reliability=ReliabilityPolicy.RELIABLE)
        
        # Subscribers
        self.emitter_sub = self.create_subscription(
            PoseStamped,
            '/model/emitter/pose',
            self.emitter_callback,
            qos
        )
        
        self.observer_sub = self.create_subscription(
            PoseStamped,
            '/model/observer/pose',
            self.observer_callback,
            qos
        )
        
        # State
        self.emitter_pose = None
        self.observer_pose = None
        
        # Timer - this will use sim time automatically
        self.update_rate = 100  # Hz
        self.timer = self.create_timer(
            1.0 / self.update_rate,
            self.process_rf
        )
        
        self.get_logger().info('RF Sim Node initialized')
    
    def emitter_callback(self, msg):
        self.emitter_pose = msg.pose.position
    
    def observer_callback(self, msg):
        self.observer_pose = msg.pose.position
    
    def process_rf(self):
        if self.emitter_pose is None or self.observer_pose is None:
            return
        
        # Your RF processing here
        # This will run synchronized with sim time
        current_time = self.get_clock().now()
        self.get_logger().info(
            f'Processing at sim time: {current_time.nanoseconds / 1e9:.3f}s'
        )
        
        # ... RF simulation code ...

def main(args=None):
    rclpy.init(args=args)
    node = RFSimNode()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
