import time
import mediapipe as mp
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image
from gesture_interface.srv import GetGesture

class GestureNode(Node):
    def __init__(self):
        super().__init__('gesture_node')
        path = self.declare_parameter('model_path', '').value
        vision = mp.tasks.vision
        self.recognizer = vision.GestureRecognizer.create_from_options(
            vision.GestureRecognizerOptions(
                base_options=mp.tasks.BaseOptions(model_asset_path=path),
                running_mode=vision.RunningMode.VIDEO))
        self.bridge = CvBridge()
        self.latest = None  # (name, score, stamp, 受信時刻)
        self.create_subscription(Image, 'image_raw', self.on_image,
                                 qos_profile_sensor_data)
        self.create_service(GetGesture, 'get_gesture', self.on_request)

    def on_image(self, msg):
        rgb = self.bridge.imgmsg_to_cv2(msg, 'rgb8')
        image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = self.recognizer.recognize_for_video(
            image, int(time.monotonic() * 1000))
        name, score = 'None', 0.0
        if result.gestures:
            top = result.gestures[0][0]
            name, score = top.category_name, top.score
        self.latest = (name, score, msg.header.stamp, time.monotonic())

    def on_request(self, request, response):
        if self.latest and time.monotonic() - self.latest[3] < 0.5:
            response.success = True
            response.gesture, response.score, response.stamp = self.latest[:3]
        return response

def main():
    rclpy.init()
    rclpy.spin(GestureNode())