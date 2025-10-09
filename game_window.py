import pygame
from player.stickman_player import Player
from world.testing_level import platform, deathBox  
from player.arm import draw_arm
from grapple.grappling_hook import GrapplingHook
from textDisplay.lives import draw_lives_text
import os
import math

ACC = 0.25
FRIC = -0.12
ROPE_SEGMENT_LENGTH = 10
GRAVITY = 0.5
speed_factor = .5


tempTextures_folder = os.path.join(os.path.dirname(__file__),"player", "tempTextures")       
armImage = pygame.image.load(os.path.join(tempTextures_folder, 'arm', 'armR.png'))


pygame.init()
width, height = 1280, 720
screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
clock = pygame.time.Clock()

playerColors = ["blue", "red", "green"]
playerPosition = pygame.Vector2(width/2, height/2)

theDeathBox = deathBox(width, 30, height)    
P1 = Player(playerPosition)

PT1 = platform(width/3, pygame.Vector2(250,550))
PT2 = platform(width/3, pygame.Vector2(width - 600, height - 100))
PT3 = platform(width/3, pygame.Vector2(width - 600, height - 350))

platforms = pygame.sprite.Group()
platforms.add(PT1)
platforms.add(PT2)
platforms.add(PT3)

playerSprites = pygame.sprite.Group()
playerSprites.add(P1)

grappling_hook = GrapplingHook()

deathboxSprite = pygame.sprite.Group()
deathboxSprite.add(theDeathBox)


running = True
while running:

  if P1.lives < 0:
    running = False

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
      running = False

    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
        grappling_hook.throw_hook(P1.pos, mouse_pos)
            
  screen.fill("white")

  draw_lives_text(screen, width, height, P1.lives)

  # Handle grappling hook throwing
  if grappling_hook.is_throwing:
    if grappling_hook.update_hook_throwing(platforms):
      # Hook attached, create rope
      grappling_hook.create_rope(P1.pos)
      P1.is_grappled = True

  # Handle keyboard input for climbing when grappled
  pressed_keys = pygame.key.get_pressed()
  if P1.is_grappled and grappling_hook.is_attached:
    if pressed_keys[pygame.K_w]:
      # Climb up
      climb_vel = grappling_hook.climb_rope(-1, climb_speed=2)
      P1.vel += climb_vel
    elif pressed_keys[pygame.K_s]:
      # Climb down
      climb_vel = grappling_hook.climb_rope(1, climb_speed=2)
      P1.vel += climb_vel
    
    # Release hook with space
    if pressed_keys[pygame.K_SPACE]:
      P1.is_grappled = False
      P1.vel.y = -10  # Jump off rope
      grappling_hook.release_hook()

  P1.move(ACC, FRIC, width, screen)

  # Apply rope physics if grappled
  if P1.is_grappled and grappling_hook.is_attached:
    grappling_hook.update_rope_physics(GRAVITY, speed_factor, platforms, P1.pos)
    
    # Apply rope constraint to player
    constraint = grappling_hook.get_rope_constraint_on_player(P1.pos)
    P1.pos += constraint
    
    # Apply swinging force
    swing_force = grappling_hook.get_swing_force(P1.pos, P1.vel)
    P1.vel -= swing_force * 0.1

  # Draw grappling hook
  grappling_hook.draw(screen)

  is_jumping = P1.handle_collision(platforms, deathboxSprite)

  playerSprites.draw(screen)
  theDeathBox.draw_platform(screen)
  draw_arm(screen, P1.pos, armImage, P1.direction)   

  for platform in platforms:
    platform.draw_platform(screen)

  pygame.display.flip()
  clock.tick(120)

pygame.quit()