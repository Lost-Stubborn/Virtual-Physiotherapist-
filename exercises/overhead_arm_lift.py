# exercises/overhead_arm_lift.py
import cv2
from base_exercise import BaseExercise

class OverheadArmLift(BaseExercise):
    requires_pose = True
    display_name = "Overhead Arm Lift"

    def __init__(self):
        super().__init__()
        self.state = "down"

    def detect(self, lm, frame):
        try:
            shoulder = lm[12]
            wrist = lm[16]
        except:
            return frame, {"reps":self.reps, "feedback":"Make full arm visible", "last_state":self.state}

        shoulder_y = shoulder.y
        wrist_y = wrist.y

        up = wrist_y < shoulder_y - 0.05
        down = wrist_y > shoulder_y + 0.05

        prev = self.state
        if up:
            self.state = "up"
        elif down:
            self.state = "down"
        else:
            self.state = "moving"

        if prev == "up" and self.state == "down":
            self.reps += 1
            self.feedback = "Nice overhead lift!"

        info = {
            "reps": self.reps,
            "feedback": self.feedback,
            "last_state": self.state
        }
        return frame, info
