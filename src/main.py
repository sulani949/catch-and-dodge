import random
import sys
import pygame

# Start Pygame and make a window
pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Catch and Dodge")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# The .exe unpacks files to a temporary folder; otherwise use this folder
BASE = getattr(sys, "_MEIPASS", ".")

# Load the pictures
basket_image = pygame.image.load(f"{BASE}/assets/basket.png").convert_alpha()
background = pygame.image.load(f"{BASE}/assets/farm.png").convert()
fruit_names = ["apple", "mango", "orange", "watermelon", "banana"]

# Load one picture for each fruit name
fruit_images = [pygame.image.load(f"{BASE}/assets/{name}.png").convert_alpha() for name in fruit_names]

# Pick the first fruit at random
fruit_image = random.choice(fruit_images)
rock_image = pygame.image.load(f"{BASE}/assets/rock.png").convert_alpha()

# Colors (red, green, blue)
FRUIT_COLOR = (255, 255, 0)
WHITE = (255, 255, 255)

# Read the saved high score, or use 0 if there is none
try:
    with open("highscore.txt") as file:
        high_score = int(file.read())
except (FileNotFoundError, ValueError):
    high_score = 0

# Write the high score to a file, so it is kept after closing
def save_high_score():
    with open("highscore.txt", "w") as file:
        file.write(str(high_score))

# The basket: x, y, width, height
basket = pygame.Rect(260, 350, 80, 30)
speed = 6

# The fruit starts just above the window, at a random place
fruit = pygame.Rect(random.randint(0, 580), -20, 30, 30)
fruit_speed = 4

# The rock starts higher, so it arrives after the fruit
rock = pygame.Rect(random.randint(0, 570), -200, 30, 30)
rock_speed = 5

score = 0
lives = 3  # The player can be hit 3 times
game_over = False
paused = False
started = False  # False while the start screen is showing

running = True
while running:
    # Check for window closing and key presses
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            # Space pauses or continues, only during play
            if event.key == pygame.K_SPACE and started and not game_over:
                paused = not paused            
            # Esc quits at any time
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                # Enter starts the game from the start screen
                if not started:
                    started = True
                # Enter restarts the game after game over
                elif game_over:
                    basket.x = 260
                    fruit.topleft = (random.randint(0, 570), -20)
                    fruit_image = random.choice(fruit_images)
                    rock.topleft = (random.randint(0, 570), -200)
                    score = 0
                    lives = 3
                    game_over = False

    # Things move only after starting and before game over
    if started and not game_over and not paused:
        # Move with the arrow keys
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            basket.x -= speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            basket.x += speed
        # Keep the basket inside the window
        basket.clamp_ip(screen.get_rect())

        # Fall faster every 10 points, up to a limit of 3 extra
        extra = min(score // 10, 3)
        fruit.y += fruit_speed + extra
        rock.y += rock_speed + extra

        # Did the basket catch the fruit?
        caught = basket.colliderect(fruit)
        if caught:
            score += 1
            # Remember the score if it is the best so far
            high_score = max(high_score, score)

        # Send a new fruit if caught or missed
        if caught or fruit.top > 400:
            fruit.topleft = (random.randint(0, 570), -20)
            fruit_image = random.choice(fruit_images)

        # Hitting a rock costs one life
        if basket.colliderect(rock):
            lives -= 1
            # Send a new rock, so one rock hits only once
            rock.topleft = (random.randint(0, 570), -200)
            # No lives left means game over
            if lives == 0:
                game_over = True
                save_high_score()

        # Send a new rock after this one falls past
        if rock.top > 400:
            rock.topleft = (random.randint(0, 570), -30)

    # Clear the screen
    screen.blit(background, (0, 0))

    if not started:
        # Draw the start screen, one line at a time
        lines = ["Catch and Dodge", "Arrows: move   Space: pause    Esc: quit", "Press Enter to start"]
        for i, line in enumerate(lines):
            text = font.render(line, True, WHITE)
            screen.blit(text, text.get_rect(center=(300, 130 + i * 70)))
    else:
        # Draw the game objects
        screen.blit(basket_image, basket)
        screen.blit(fruit_image, fruit)
        screen.blit(rock_image, rock)

        # Show the score and the lives left
        text = font.render(f"Score: {score}   Lives: {lives}   Best: {high_score}", True, WHITE)        
        screen.blit(text, (10, 10))

        # Show the pause message
        if paused:
            message = font.render("Paused. Press Space to continue", True, WHITE)
            screen.blit(message, message.get_rect(center=(300, 200)))

        # Show the game over message
        if game_over:
            message = font.render("Game Over!\nEnter: restart  Esc: quit", True, WHITE)
            screen.blit(message, message.get_rect(center=(300, 200)))

    # Show the new frame
    pygame.display.flip()

    # Run 60 times per second
    clock.tick(60)

# Save again in case the player quits in the middle of a game
save_high_score()

pygame.quit()