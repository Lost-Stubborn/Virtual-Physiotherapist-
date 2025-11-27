# exercises/arm_circles.py
import cv2
from base_exercise import BaseExercise

class ArmCircles(BaseExercise):
    requires_pose = True
    display_name = "Arm Circles"

    def __init__(self):
        super().__init__()
        self.state = "down"
        self.direction = "forward"
        self.feedback = ""

    def detect(self, lm, frame):
        try:
            r_sh = lm[12]
            r_wr = lm[16]
        except:
            return frame, {"reps":self.reps,"feedback":"Raise arm to shoulder height",
                           "last_state":self.state}

        wrist_y = r_wr.y
        sh_y = r_sh.y

        # arm height threshold
        is_raised = abs(wrist_y - sh_y) < 0.05

        # vertical oscillation
        up = wrist_y < sh_y - 0.02
        down = wrist_y > sh_y + 0.05

        prev = self.state

        if up:
            self.state = "up"
        elif down:
            self.state = "down"
        else:
            self.state = "mid"

        # rep = up -> down
        if prev == "up" and self.state == "down" and is_raised:
            self.reps += 1
            self.feedback = f"Good {self.direction} circle!"
            if self.reps % 10 == 0:
                self.direction = "backward" if self.direction == "forward" else "forward"

        info = {
            "reps": self.reps,
            "feedback": self.feedback,
            "last_state": self.state
        }

        return frame, info
