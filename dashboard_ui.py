# dashboard_ui.py
import os
import csv
import pygame
import matplotlib.pyplot as plt
from collections import defaultdict

pygame.init()
WIDTH, HEIGHT = 900, 600
WHITE = (255,255,255)
BLACK = (0,0,0)
FONT = pygame.font.Font(None, 34)
SMALL = pygame.font.Font(None, 24)

def read_user_log(username):
    file = os.path.join("user_data", "logs", f"{username}_log.csv")
    data = defaultdict(list)
    if not os.path.exists(file):
        return data
    with open(file, "r") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            ts, exercise, reps, feedback = row
            try:
                reps = int(reps)
            except:
                reps = 0
            data[exercise].append((ts, reps, feedback))
    return data

def show_dashboard(username):
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(f"{username} — Dashboard")
    clock = pygame.time.Clock()
    data = read_user_log(username)

    # prepare summary
    summary_lines = []
    for ex, items in data.items():
        total = sum(i[1] for i in items)
        sessions = len(items)
        last = items[-1][1] if items else 0
        summary_lines.append(f"{ex}: total reps {total}, sessions {sessions}, last {last}")

    running = True
    while running:
        screen.fill(WHITE)
        screen.blit(FONT.render(f"Dashboard — {username}", True, BLACK), (20, 20))
        # screen.blit(SMALL.render("Press B to go back to menu. Press C to view charts.", True, BLACK), (20, 60))
        pygame.draw.rect(screen, (220,220,220), (20, 50, 860, 40))
        screen.blit(FONT.render("Press B = Back | Press C = Charts", True, BLACK), (30, 55))


        # draw summary
        y = 110
        if not summary_lines:
            screen.blit(SMALL.render("No session data yet.", True, BLACK), (20, y))
        else:
            for line in summary_lines:
                screen.blit(SMALL.render(line, True, BLACK), (20, y))
                y += 30

        # recent entries (last 5)
        screen.blit(FONT.render("Recent entries:", True, BLACK), (480, 110))
        y2 = 150
        for ex, items in data.items():
            for ts, reps, fb in items[-5:]:
                screen.blit(SMALL.render(f"{ex} | {ts.split('T')[0]} | reps:{reps} | {fb}", True, BLACK), (480, y2))
                y2 += 24
                if y2 > HEIGHT - 40:
                    break

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_b:
                    running = False
                    return "back"
                if event.key == pygame.K_c:
                    # open chart
                    show_charts(data, username)

        clock.tick(20)

def show_charts(data, username):
    plt.figure(figsize=(8,4))
    for ex, items in data.items():
        reps = [i[1] for i in items]
        if reps:
            plt.plot(reps, label=ex)
    plt.title(f"{username} - Reps per session (per exercise)")
    plt.xlabel("Session index")
    plt.ylabel("Reps")
    plt.legend()
    plt.tight_layout()
    plt.show()
