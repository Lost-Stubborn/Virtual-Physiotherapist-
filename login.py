# login.py
import pygame
import sys
from user_manager import UserManager

pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Login - Virtual Physio")
TITLE_FONT = pygame.font.Font(None, 60)
FONT = pygame.font.Font(None, 36)
SMALL = pygame.font.Font(None, 28)
WHITE = (255,255,255)
BLACK = (0,0,0)

class LoginScreen:
    def __init__(self):
        self.um = UserManager()
        self.username = ""
        self.password = ""
        self.active = "username"
        self.msg = ""

    def draw(self):
        screen.fill(WHITE)
        title = TITLE_FONT.render("Physio Assistant — Login", True, BLACK)
        screen.blit(title, (120, 40))

        # Username
        screen.blit(FONT.render("Username:", True, BLACK), (120, 180))
        pygame.draw.rect(screen, BLACK, (320, 180, 420, 40), 2)
        screen.blit(SMALL.render(self.username, True, BLACK), (330, 190))

        # Password
        screen.blit(FONT.render("Password:", True, BLACK), (120, 260))
        pygame.draw.rect(screen, BLACK, (320, 260, 420, 40), 2)
        screen.blit(SMALL.render("*"*len(self.password), True, BLACK), (330, 270))

        # Footer
        screen.blit(SMALL.render("TAB to switch field, ENTER to submit, ESC to quit", True, BLACK), (120, 340))
        screen.blit(SMALL.render(self.msg, True, (200,0,0)), (120, 380))
        pygame.display.flip()

    def run(self):
        clock = pygame.time.Clock()
        while True:
            self.draw()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
                    elif event.key == pygame.K_TAB:
                        self.active = "password" if self.active == "username" else "username"
                    elif event.key == pygame.K_RETURN:
                        if self.um.verify(self.username.strip(), self.password):
                            return self.username.strip()
                        else:
                            self.msg = "Invalid username/password. Try demo/demo"
                            self.password = ""
                    elif event.key == pygame.K_BACKSPACE:
                        if self.active == "username":
                            self.username = self.username[:-1]
                        else:
                            self.password = self.password[:-1]
                    else:
                        ch = event.unicode
                        if self.active == "username":
                            self.username += ch
                        else:
                            self.password += ch
            clock.tick(30)
