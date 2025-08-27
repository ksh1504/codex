import pygame
import sys
import argparse

WIDTH, HEIGHT = 800, 400
PLAYER_SPEED = 5
ATTACK_RANGE = 40
ATTACK_COOLDOWN = 500  # milliseconds
MAX_HEALTH = 10

class Stickman:
    def __init__(self, x, color, controls):
        self.x = x
        self.y = HEIGHT - 100
        self.color = color
        self.controls = controls
        self.health = MAX_HEALTH
        self.last_attack = 0

    def move(self, keys):
        if keys[self.controls['left']]:
            self.x -= PLAYER_SPEED
        if keys[self.controls['right']]:
            self.x += PLAYER_SPEED
        self.x = max(20, min(WIDTH - 20, self.x))

    def can_attack(self):
        return pygame.time.get_ticks() - self.last_attack > ATTACK_COOLDOWN

    def attack(self, opponent):
        if abs(self.x - opponent.x) < ATTACK_RANGE and self.can_attack():
            opponent.health -= 1
            self.last_attack = pygame.time.get_ticks()

    def draw(self, screen):
        # simple stickman: head, body, arms, legs
        head_radius = 10
        body_length = 40
        pygame.draw.circle(screen, self.color, (self.x, self.y - body_length), head_radius, 2)
        pygame.draw.line(screen, self.color, (self.x, self.y - body_length + head_radius), (self.x, self.y), 2)
        pygame.draw.line(screen, self.color, (self.x, self.y - 20), (self.x - 15, self.y - 10), 2)
        pygame.draw.line(screen, self.color, (self.x, self.y - 20), (self.x + 15, self.y - 10), 2)
        pygame.draw.line(screen, self.color, (self.x, self.y), (self.x - 15, self.y + 20), 2)
        pygame.draw.line(screen, self.color, (self.x, self.y), (self.x + 15, self.y + 20), 2)


def draw_health(screen, player, y):
    font = pygame.font.SysFont(None, 24)
    text = font.render(f"Health: {player.health}", True, player.color)
    screen.blit(text, (10 if player.color == (255, 0, 0) else WIDTH - 110, y))


def main(test=False):
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Stickman Fight")
    clock = pygame.time.Clock()

    p1 = Stickman(100, (255, 0, 0), {'left': pygame.K_a, 'right': pygame.K_d, 'attack': pygame.K_w})
    p2 = Stickman(WIDTH - 100, (0, 0, 255), {'left': pygame.K_LEFT, 'right': pygame.K_RIGHT, 'attack': pygame.K_UP})

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == p1.controls['attack']:
                    p1.attack(p2)
                elif event.key == p2.controls['attack']:
                    p2.attack(p1)

        keys = pygame.key.get_pressed()
        p1.move(keys)
        p2.move(keys)

        screen.fill((255, 255, 255))
        p1.draw(screen)
        p2.draw(screen)
        draw_health(screen, p1, 10)
        draw_health(screen, p2, 10)

        if p1.health <= 0 or p2.health <= 0:
            font = pygame.font.SysFont(None, 48)
            winner = "Blue" if p1.health <= 0 else "Red"
            text = font.render(f"{winner} wins!", True, (0, 0, 0))
            screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2))
            pygame.display.flip()
            pygame.time.wait(2000)
            running = False
        else:
            pygame.display.flip()

        clock.tick(60)
        if test and pygame.time.get_ticks() > 1000:
            running = False

    pygame.quit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Stickman fight game")
    parser.add_argument('--test', action='store_true', help='Run in test mode')
    args = parser.parse_args()
    main(test=args.test)
