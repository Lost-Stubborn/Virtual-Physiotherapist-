# main.py
import cv2
import mediapipe as mp
import pygame
import sys
import time
import os


from utils.logger import Logger
from dashboard_ui import show_dashboard
from exercise_manager import get_exercise_list, create_exercise
from utils.draw_utils import draw_overlay
from login import LoginScreen
from register import RegisterScreen
from menu_ui import MenuUI

# Mediapipe
mp_hands = mp.solutions.hands
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Virtual Geriatric Physiotherapy Assistant")

font = pygame.font.Font(None, 40)
WHITE, BLACK = (255,255,255), (0,0,0)


# ---------------------------------------------------------
# WELCOME SCREEN
# ---------------------------------------------------------
def welcome_screen():
    screen.fill(WHITE)
    options = ["Login", "Register", "Exit"]
    y = 150
    for i, opt in enumerate(options, start=1):
        text = font.render(f"{i}. {opt}", True, BLACK)
        screen.blit(text, (350, y))
        y += 60
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.unicode == "1":
                    return "login"
                if event.unicode == "2":
                    return "register"
                if event.unicode == "3":
                    sys.exit()


# ---------------------------------------------------------
# EXERCISE RUNNER
# ---------------------------------------------------------
def run_exercise(exercise_name, username, logger):
    exercise = create_exercise(exercise_name)
    cap = cv2.VideoCapture(0)
    # Create user directory
    user_dir = os.path.join("records", username)
    os.makedirs(user_dir, exist_ok=True)

    # Create exercise directory inside user
    exercise_dir = os.path.join(user_dir, "exercises", exercise_name.replace(" ", "_"))
    os.makedirs(exercise_dir, exist_ok=True)

    # Determine session number
    existing_videos = [
        f for f in os.listdir(exercise_dir)
        if f.startswith("session_") and f.endswith(".mp4")
    ]
    session_no = len(existing_videos) + 1

    # Define save path
    video_path = os.path.join(exercise_dir, f"session_{session_no}.mp4")

    # Setup video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(video_path, fourcc, 25.0, (1280, 720))

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.5, min_tracking_confidence=0.5)
    pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

    prev_reps = getattr(exercise, "reps", 0)
    last_log = time.time()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.resize(frame, (1280,720))
        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        info = {"reps": prev_reps, "feedback": "Waiting...", "last_state": "idle"}

        # Hand exercises
        if getattr(exercise, "requires_hands", False):
            result = hands.process(rgb)
            if result.multi_hand_landmarks:
                lm = result.multi_hand_landmarks[0]
                frame, info = exercise.detect(lm, frame)
                mp_drawing.draw_landmarks(frame, lm, mp_hands.HAND_CONNECTIONS)
            else:
                info["feedback"] = "Show your hand clearly."

        # Pose exercises
        elif getattr(exercise, "requires_pose", False):
            result = pose.process(rgb)
            if result.pose_landmarks:
                lm = result.pose_landmarks.landmark
                frame, info = exercise.detect(lm, frame)
                mp_drawing.draw_landmarks(frame, result.pose_landmarks, mp_pose.POSE_CONNECTIONS)
            else:
                info["feedback"] = "Sit/stand clearly in camera."

        # Overlay
        frame = draw_overlay(frame, info["reps"], info["last_state"], info["feedback"])
        cv2.imshow("Virtual Physiotherapy", frame)
        out.write(frame)


        # Logging reps
        if info["reps"] > prev_reps and (time.time() - last_log) > 0.3:
            logger.log(exercise_name, info["reps"], info["feedback"])
            prev_reps = info["reps"]
            last_log = time.time()

        if cv2.waitKey(5) & 0xFF == ord('q'):
            break
    
    out.release()
    cap.release()
    cv2.destroyAllWindows()


# ---------------------------------------------------------
# MENU WRAPPER
# ---------------------------------------------------------
def menu(username, logger):
    exercises = get_exercise_list()
    ui = MenuUI(exercises)
    action = ui.run()

    if action is None:
        return None

    if action == "dashboard":
        return "dashboard"

    if action == "logout":
        return "logout"

    if action == "exit":
        return "exit"

    if isinstance(action, tuple) and action[0] == "exercise":
        return action[1]  # exercise name


# ---------------------------------------------------------
# MAIN APPLICATION LOOP
# ---------------------------------------------------------
def main():

    while True:

        # --------------------
        # WELCOME SCREEN
        # --------------------
        choice = welcome_screen()

        if choice == "login":
            username = LoginScreen().run()

        elif choice == "register":
            reg = RegisterScreen()
            new_user = reg.run()
            if new_user:
                username = new_user
            else:
                continue

        logger = Logger(username)

        # --------------------
        # MENU LOOP
        # --------------------
        while True:

            choice = menu(username, logger)

            if choice == "dashboard":
                show_dashboard(username)

            elif choice == "logout":
                break   # go back to welcome screen

            elif choice == "exit":
                pygame.quit()
                sys.exit()

            elif choice is None:
                continue

            else:
                run_exercise(choice, username, logger)


if __name__ == "__main__":
    main()



# # main.py
# import cv2
# import mediapipe as mp
# import pygame
# import sys
# import time

# from utils.logger import Logger
# from dashboard_ui import show_dashboard
# from exercise_manager import get_exercise_list, create_exercise
# from utils.draw_utils import draw_overlay
# from login import LoginScreen
# from register import RegisterScreen
# from menu_ui import MenuUI



# # Mediapipe
# mp_hands = mp.solutions.hands
# mp_pose = mp.solutions.pose
# mp_drawing = mp.solutions.drawing_utils

# pygame.init()
# WIDTH, HEIGHT = 900, 600
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Virtual Geriatric Physiotherapy Assistant")
# font = pygame.font.Font(None, 40)
# WHITE, BLACK = (255,255,255), (0,0,0)

# def welcome_screen():
#     screen.fill(WHITE)
#     options = ["Login", "Register", "Exit"]
#     y = 150
#     for i, opt in enumerate(options, start=1):
#         text = font.render(f"{i}. {opt}", True, BLACK)
#         screen.blit(text, (350, y))
#         y += 60
#     pygame.display.flip()

#     while True:
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 sys.exit()

#             if event.type == pygame.KEYDOWN:
#                 if event.unicode == "1":
#                     return "login"
#                 if event.unicode == "2":
#                     return "register"
#                 if event.unicode == "3":
#                     sys.exit()


# def run_exercise(exercise_name, username, logger):
#     exercise = create_exercise(exercise_name)
#     cap = cv2.VideoCapture(0)
#     cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
#     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)


#     hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.5, min_tracking_confidence=0.5)
#     pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

#     prev_reps = exercise.reps if hasattr(exercise, "reps") else 0
#     last_log_time = time.time()

#     while cap.isOpened():
#         ret, frame = cap.read()
#         frame = cv2.resize(frame, (1280, 720))

#         if not ret:
#             break

#         frame = cv2.flip(frame, 1)
#         rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         info = {"reps": prev_reps, "feedback": "Waiting...", "last_state": "idle"}

#         if getattr(exercise, "requires_hands", False):
#             results = hands.process(rgb)
#             if results.multi_hand_landmarks:
#                 hand_landmarks = results.multi_hand_landmarks[0]
#                 frame, info = exercise.detect(hand_landmarks, frame)
#                 mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
#             else:
#                 info["feedback"] = "Show your hand clearly to the camera"

#         elif getattr(exercise, "requires_pose", False):
#             results = pose.process(rgb)
#             if results.pose_landmarks:
#                 pose_landmarks = results.pose_landmarks.landmark
#                 frame, info = exercise.detect(pose_landmarks, frame)
#                 mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)
#             else:
#                 info["feedback"] = "Sit so camera can see your torso and arms"

#         else:
#             results = hands.process(rgb)
#             if results.multi_hand_landmarks:
#                 hand_landmarks = results.multi_hand_landmarks[0]
#                 frame, info = exercise.detect(hand_landmarks, frame)
#                 mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

#         # overlay
#         frame = draw_overlay(frame, reps=info.get("reps",0), state=info.get("last_state",""), feedback=info.get("feedback",""))
#         cv2.imshow("Virtual Physiotherapy", frame)

#         # log when reps increased (debounced to avoid spamming)
#         current_reps = info.get("reps", prev_reps)
#         if current_reps > prev_reps and (time.time() - last_log_time) > 0.4:
#             # record single log entry with current total reps and feedback
#             logger.log(exercise_name, current_reps, info.get("feedback",""))
#             prev_reps = current_reps
#             last_log_time = time.time()

#         key = cv2.waitKey(10) & 0xFF
#         if key == ord('q'):
#             break

#     cap.release()
#     cv2.destroyAllWindows()

# def menu(username, logger):
#     exercises = get_exercise_list()
#     ui = MenuUI(exercises)
#     action = ui.run()

#     if action is None:
#         return None

#     if action == "dashboard":
#         return "dashboard"

#     if action == "logout":
#         return "logout"

#     if action == "exit":
#         return "exit"

#     if isinstance(action, tuple) and action[0] == "exercise":
#         return action[1]  # exercise name


# # def menu(username, logger):
# #     screen.fill(WHITE)
# #     exercises = get_exercise_list()
    
# #     # ADD DASHBOARD, LOGOUT, EXIT
# #     menu_items = exercises + ["View My Dashboard", "Logout", "Exit"]

# #     y = 50
# #     for idx, name in enumerate(menu_items, start=1):
# #         text = font.render(f"{idx}. {name}", True, BLACK)
# #         screen.blit(text, (50, y))
# #         y += 50

# #     pygame.display.flip()
# #     return menu_items


# # def menu(username, logger):
# #     screen.fill(WHITE)
# #     exercises = get_exercise_list()
# #     # add dashboard option at end
# #     exercises_with_dashboard = exercises + ["View My Dashboard", "Logout", "Exit"]
# #     y = 50
# #     for idx, name in enumerate(exercises_with_dashboard, start=1):
# #         text = font.render(f"{idx}. {name}", True, BLACK)
# #         screen.blit(text, (50, y))
# #         y += 50
# #     pygame.display.flip()
# #     return exercises_with_dashboard

# def main():
#     # Login first
#     # login = LoginScreen()
#     # username = login.run()
#     # logger = Logger(username)
#     while True:
#         choice = welcome_screen()

#         if choice == "login":
#             username = LoginScreen().run()

#         elif choice == "register":
#             reg = RegisterScreen()
#             user = reg.run()
#             if user:
#                 username = user   # auto-login after register
#             else:
#                 continue  # back to welcome
        
#         elif choice == "View My Dashboard":
#             show_dashboard(username)


#         # At this point, we have a logged in user
#         logger = Logger(username)

#         # Now show the exercise menu

#         running = True
#         while running:
#             exercises = menu(username, logger)
#             for event in pygame.event.get():
#                 if event.type == pygame.QUIT:
#                     running = False
#                     sys.exit()
                
#                 choice = menu(username, logger)

#                 if choice == "dashboard":
#                     show_dashboard(username)
#                 elif choice == "logout":
#                     ...
#                 elif choice == "exit":
#                     ...
#                 else:
#                     run_exercise(...)


#                         # idx = int(event.unicode) - 1
#                         # if 0 <= idx < len(exercises):
#                         #     choice = exercises[idx]
#                         #     if choice == "View My Dashboard":
#                         #         res = show_dashboard(username)
#                         #         if res == "quit":
#                         #             running = False
#                         #             sys.exit()
#                         #     elif choice == "Logout":
#                         #         # re-run login
#                         #         username = LoginScreen().run()
#                         #         logger = Logger(username)
#                         #     elif choice == "Exit":
#                         #         running = False
#                         #         sys.exit()
#                         #     else:
#                         #         # run exercise
#                         #         run_exercise(choice, username, logger)
#                     except ValueError:
#                         pass

# if __name__ == "__main__":
#     main()














# # main.py
# import cv2
# import mediapipe as mp
# import pygame
# import sys
# from exercise_manager import get_exercise_list, create_exercise
# from utils.draw_utils import draw_overlay

# # Mediapipe pipelines
# mp_hands = mp.solutions.hands
# mp_pose = mp.solutions.pose
# mp_drawing = mp.solutions.drawing_utils

# # Pygame UI
# pygame.init()
# WIDTH, HEIGHT = 900, 600
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Virtual Geriatric Physiotherapy Assistant")
# font = pygame.font.Font(None, 40)
# WHITE, BLACK = (255,255,255), (0,0,0)

# def run_exercise(exercise_name):
#     exercise = create_exercise(exercise_name)

#     # Step-by-step cue setup
#     # cue_steps = getattr(exercise, "cue_steps", ["Get ready..."])
#     # cue_manager = CueManager(cue_steps, hold_time=3)
#     # cue_done = False
#     cap = cv2.VideoCapture(0)

#     # initialize both; we'll use the one we need
#     hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.5, min_tracking_confidence=0.5)
#     pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             break

#         frame = cv2.flip(frame, 1)
#         rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#         # default info if nothing detected
#         info = {"reps": 0, "feedback": "Waiting for input...", "last_state": "idle"}

#         if getattr(exercise, "requires_hands", False):
#             results = hands.process(rgb)
#             # if not cue_done:
#             #     frame, cue_done = cue_manager.draw(frame)
#             #     cv2.imshow("Virtual Physiotherapy", frame)
#             #     if cv2.waitKey(10) & 0xFF == ord('q'):
#             #         break
#             #     continue

#             if results.multi_hand_landmarks:
#                 hand_landmarks = results.multi_hand_landmarks[0]
#                 frame, info = exercise.detect(hand_landmarks, frame)
#                 mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
#             else:
#                 info["feedback"] = "Show your hand clearly to the camera"

#         elif getattr(exercise, "requires_pose", False):
#             results = pose.process(rgb)
#             # if not cue_done:
#             #     frame, cue_done = cue_manager.draw(frame)
#             #     cv2.imshow("Virtual Physiotherapy", frame)
#             #     if cv2.waitKey(10) & 0xFF == ord('q'):
#             #         break
#             #     continue


#             if results.pose_landmarks:
#                 pose_landmarks = results.pose_landmarks.landmark
#                 frame, info = exercise.detect(pose_landmarks, frame)
#                 mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)
#             else:
#                 info["feedback"] = "Sit so camera can see your torso and arms"

#         else:
#             # fallback - attempt hands by default
#             results = hands.process(rgb)
#             # if not cue_done:
#             #     frame, cue_done = cue_manager.draw(frame)
#             #     cv2.imshow("Virtual Physiotherapy", frame)
#             #     if cv2.waitKey(10) & 0xFF == ord('q'):
#             #         break
#             #     continue


#             if results.multi_hand_landmarks:
#                 hand_landmarks = results.multi_hand_landmarks[0]
#                 frame, info = exercise.detect(hand_landmarks, frame)
#                 mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

#         # overlay
#         frame = draw_overlay(frame, reps=info.get("reps",0), state=info.get("last_state",""), feedback=info.get("feedback",""))
#         cv2.imshow("Virtual Physiotherapy", frame)

#         if cv2.waitKey(10) & 0xFF == ord("q"):
#             break

#     cap.release()
#     cv2.destroyAllWindows()

# def menu():
#     screen.fill(WHITE)
#     exercises = get_exercise_list()
#     y = 50
#     for idx, name in enumerate(exercises, start=1):
#         text = font.render(f"{idx}. {name}", True, BLACK)
#         screen.blit(text, (50, y))
#         y += 50
#     pygame.display.flip()
#     return exercises

# def main():
#     running = True
#     while running:
#         exercises = menu()
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 running = False
#                 sys.exit()
#             if event.type == pygame.KEYDOWN:
#                 try:
#                     idx = int(event.unicode) - 1
#                     if 0 <= idx < len(exercises):
#                         run_exercise(exercises[idx])
#                 except ValueError:
#                     pass

# if __name__ == "__main__":
#     main()
