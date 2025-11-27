# exercises/shoulder_blade_squeeze.py
import cv2
from base_exercise import BaseExercise

class ShoulderBladeSqueeze(BaseExercise):
    requires_pose = True
    display_name = "Shoulder Blade Squeezes"

    def __init__(self):
        super().__init__()
        self.state = "relax"
        self.base_width = None

    def _dist(self, a, b):
        return ((a.x - b.x)**2 + (a.y - b.y)**2)**0.5

    def detect(self, lm, frame):
        try:
            left_sh = lm[11]
            right_sh = lm[12]
        except:
            return frame, {"reps": self.reps, "feedback": "Sit straight in camera view", "last_state": self.state}

        current_width = self._dist(left_sh, right_sh)

        if self.base_width is None:
            self.base_width = current_width  # calibrate at first frame

        # shoulders squeeze inward = width decreases
        squeezed = current_width < self.base_width * 0.92
        relaxed = current_width > self.base_width * 0.98

        prev = self.state

        if squeezed:
            self.state = "squeezed"
        elif relaxed:
            self.state = "relaxed"
        else:
            self.state = "moving"

        if prev == "squeezed" and self.state == "relaxed":
            self.reps += 1
            self.feedback = "Good scapular squeeze!"

        info = {
            "reps": self.reps,
            "feedback": self.feedback,
            "last_state": self.state
        }
        return frame, info
