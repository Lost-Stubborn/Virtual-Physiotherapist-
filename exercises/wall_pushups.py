# exercises/wall_pushups.py
import cv2
from base_exercise import BaseExercise

class WallPushUps(BaseExercise):
    requires_pose = True
    display_name = "Wall Push-Ups"

    def __init__(self):
        super().__init__()
        self.state = "back"

    def detect(self, lm, frame):
        try:
            nose = lm[0]
            shoulder = lm[12]
        except:
            return frame, {"reps": self.reps, "feedback": "Stand facing camera", "last_state": self.state}

        # Use nose depth proxy via y-distance
        forward = nose.z < shoulder.z - 0.1   # leaning forward
        back = nose.z > shoulder.z + 0.1      # leaning back

        prev = self.state
        if forward:
            self.state = "forward"
        elif back:
            self.state = "back"
        else:
            self.state = "moving"

        if prev == "forward" and self.state == "back":
            self.reps += 1
            self.feedback = "Good push-up!"

        info = {
            "reps": self.reps,
            "feedback": self.feedback,
            "last_state": self.state
        }
        return frame, info
