# exercises/hand_tendon_glide.py
import cv2
import math
import time
from base_exercise import BaseExercise

class HandTendonGlide(BaseExercise):

    cue_steps = [
        "Sit comfortably and raise your hand toward the camera",
        "Spread your fingers gently and relax your wrist",
        "Make sure your whole hand is visible on screen",
        "Start by fully opening your fingers",
        "Now curl your fingers into a fist slowly",
        "Open and close your hand gently to warm up"
    ]

    requires_hands = True
    display_name = "Hand Tendon Glide"

    def __init__(self):
        super().__init__()
        self.state = "open"
        self.last_transition_time = time.time()
        self.feedback = ""

    def _angle_between(self, a, b):
        ax, ay = a
        bx, by = b
        num = ax*bx + ay*by
        den = (math.hypot(ax,ay) * math.hypot(bx,by)) + 1e-6
        cosv = max(min(num/den, 1.0), -1.0)
        return math.degrees(math.acos(cosv))

    def finger_curled_angle(self, lm, mcp_idx, pip_idx, tip_idx):
        mcp = (lm[mcp_idx].x, lm[mcp_idx].y)
        pip = (lm[pip_idx].x, lm[pip_idx].y)
        tip = (lm[tip_idx].x, lm[tip_idx].y)
        v1 = (mcp[0]-pip[0], mcp[1]-pip[1])
        v2 = (tip[0]-pip[0], tip[1]-pip[1])
        return self._angle_between(v1, v2)

    def detect(self, hand_landmarks, frame):
        lm = hand_landmarks.landmark
        fingers = [(5,6,8), (9,10,12), (13,14,16), (17,18,20)]
        angles = [self.finger_curled_angle(lm, m,p,t) for (m,p,t) in fingers]
        avg_angle = sum(angles)/len(angles)

        OPEN_THRESHOLD = 150
        FIST_THRESHOLD = 100

        prev_state = self.state
        now = time.time()
        if avg_angle >= OPEN_THRESHOLD:
            curr_state = "open"
        elif avg_angle <= FIST_THRESHOLD:
            curr_state = "fist"
        else:
            curr_state = "half"

        # debounce transitions
        if curr_state != prev_state and (now - self.last_transition_time) > 0.3:
            if prev_state == "fist" and curr_state == "open":
                self.reps += 1
                self.feedback = "Good rep"
            else:
                # keep gentle guidance
                self.feedback = ""
            self.last_transition_time = now

        self.state = curr_state

        # feedback rules
        if curr_state == "half":
            self.feedback = "Incomplete fist - curl more"
        elif curr_state == "open":
            self.feedback = "Good extension"

        # overlay angles (big readable)
        for i, ang in enumerate(angles):
            cv2.putText(frame, f"{['Idx','Mid','Rng','Pnk'][i]}:{int(ang)}",
                        (10, 140 + i*22), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0,0,0), 2)

        info = {"reps": self.reps, "feedback": self.feedback, "last_state": self.state}
        return frame, info
    