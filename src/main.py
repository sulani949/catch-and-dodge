import random
import pygame

# Start Pygame and make a window
pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Catch and Dodge")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# The basket: x, y, width, height
basket = pygame.Rect(260, 350, 80, 20)
speed = 6

# The fruit starts just above the window, at a random place
fruit = pygame.Rect(random.randint(0, 580), -20, 20, 20)
fruit_speed = 4
score = 0

running = True
while running:
    # Check if the player closed the window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move with the arrow keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        basket.x -= speed
    if keys[pygame.K_RIGHT]:
        basket.x += speed

    # Keep the basket inside the window
    basket.clamp_ip(screen.get_rect())

    # Make the fruit fall
    fruit.y += fruit_speed

    # Did the basket catch it?
    caught = basket.colliderect(fruit)
    if caught:
        score += 1

    # Send a new fruit if caught or missed
    if caught or fruit.top > 400:
        fruit.x = random.randint(0, 580)
        fruit.y = -20
  
    # Draw everything
    screen.fill((30, 30, 50))
    pygame.draw.rect(screen, (230, 180, 80), basket)
    pygame.draw.ellipse(screen, (220, 60, 60), fruit)

    # Show the score
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    
    pygame.display.flip()

    # Run 60 times per second
    clock.tick(60)

pygame.quit()