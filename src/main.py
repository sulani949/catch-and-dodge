import random
import pygame

# Start Pygame and make a window
pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Catch and Dodge")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

FRUIT_COLOR = (255, 255, 0) 

# The basket: x, y, width, height
basket = pygame.Rect(260, 350, 80, 20)
speed = 6

# The fruit starts just above the window, at a random place
fruit = pygame.Rect(random.randint(0, 580), -20, 20, 20)
fruit_speed = 4

# The rock starts higher, so it arrives after the fruit
rock = pygame.Rect(random.randint(0, 570), -200, 30, 30)
rock_speed = 5

score = 0
game_over = False

running = True
while running:
    # Check if the player closed the window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            # Restart, only after game over
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and game_over:
                basket.x = 260
                fruit.topleft = (random.randint(0, 580), -20)
                rock.topleft = (random.randint(0, 570), -200)
                score = 0
                game_over = False

    # Move with the arrow keys while game is not over
    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            basket.x -= speed
        if keys[pygame.K_RIGHT]:
            basket.x += speed
        # Keep the basket inside the window
        basket.clamp_ip(screen.get_rect())

        # Make the fruit fall while increasing speed
        extra = min(score // 5, 6)
        fruit.y += fruit_speed + extra
        rock.y += rock_speed + extra

        # Did the basket catch it?
        caught = basket.colliderect(fruit)
        if caught:
            score += 1

        # Send a new fruit if caught or missed
        if caught or fruit.top > 400:
            fruit.topleft = (random.randint(0, 580), -20)

        # Hitting a rock ends the game
        if basket.colliderect(rock):
            game_over = True

        # Send a new rock after this one falls past
        if rock.top > 400:
            rock.topleft = (random.randint(0, 570), -30)

    # Draw everything
    screen.fill((30, 30, 50))
    pygame.draw.rect(screen, (230, 180, 80), basket)
    pygame.draw.ellipse(screen, FRUIT_COLOR, fruit)
    pygame.draw.ellipse(screen, (140, 140, 140), rock)

    # Show the score
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    if game_over:
        message = font.render("Game Over!\nEnter: restart  Esc: quit", True, (255, 255, 255))
        screen.blit(message, message.get_rect(center=(300, 200)))

    pygame.display.flip()
    
    # Run 60 times per second
    clock.tick(60)

pygame.quit()