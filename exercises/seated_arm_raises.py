# exercises/seated_arm_raises.py
import cv2
import math
from base_exercise import BaseExercise

class SeatedArmRaises(BaseExercise):
    """
    Detects front raises + side raises.
    Counts a rep each time arms reach shoulder height and return down.
    """
    requires_pose = True
    display_name = "Seated Arm Raises (Front + Side)"

    def __init__(self):
        super().__init__()
        self.state = "down"
        self.reps = 0
        self.feedback = ""

    def _dist(self, a, b):
        return math.hypot(a[0]-b[0], a[1]-b[1])

    def detect(self, lm, frame):
        try:
            # Using right arm for detection (12 shoulder, 14 elbow, 16 wrist)
            shoulder = (lm[12].x, lm[12].y)
            elbow = (lm[14].x, lm[14].y)
            wrist = (lm[16].x, lm[16].y)
        except:
            return frame, {"reps": self.reps, "feedback": "Move into view", "last_state": self.state}

        # Vertical threshold relative to shoulder
        shoulder_y = shoulder[1]
        wrist_y = wrist[1]

        # LOWER POSITION → wrist below shoulder
        is_down = wrist_y > shoulder_y + 0.1
        # RAISED POSITION → wrist at or above shoulder
        is_up = wrist_y <= shoulder_y + 0.02

        prev = self.state
        if is_down:
            self.state = "down"
        elif is_up:
            self.state = "up"
        else:
            self.state = "moving"

        # Count when up → down
        if prev == "up" and self.state == "down":
            self.reps += 1
            self.feedback = "Good front/side raise!"

        if self.state == "up":
            self.feedback = "Arms up"
        elif self.state == "down":
            self.feedback = "Arms down"
        else:
            self.feedback = "Raising…"

        info = {"reps": self.reps, "feedback": self.feedback, "last_state": self.state}
        return frame, info
