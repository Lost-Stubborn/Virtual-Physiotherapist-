# utils/draw_utils.py
import cv2

def draw_overlay(frame, reps=0, state="idle", feedback=""):
    # neat white panel top-left
    cv2.rectangle(frame, (0,0), (380, 120), (255,255,255), -1)
    cv2.putText(frame, f"Reps: {reps}", (15, 36), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,0,0), 2)
    cv2.putText(frame, f"State: {state}", (15, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,0), 2)
    cv2.putText(frame, f"Feedback: {feedback}", (15, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1)
    return frame
