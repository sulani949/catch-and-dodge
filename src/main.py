import pygame

# Start Pygame and make a window
pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Catch and Dodge")
clock = pygame.time.Clock()

# The basket: x, y, width, height
basket = pygame.Rect(260, 350, 80, 20)
speed = 6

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

    # Draw everything
    screen.fill((30, 30, 50))
    pygame.draw.rect(screen, (230, 180, 80), basket)
    pygame.display.flip()

    # Run 60 times per second
    clock.tick(60)

pygame.quit()