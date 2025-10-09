import pygame
from player.stickman_player import Player
from world.testing_level import platform, deathBox  
from player.arm import draw_arm
# from grapple.grappling_hook import GrapplingHook  # REMOVED: Old grappling implementation
from grapple.simple_hook import SimpleGrapplingHook  # NEW: Simple grappling implementation
from textDisplay.lives import draw_lives_text
import os
import math

ACC = 0.25
FRIC = -0.12
# ROPE_SEGMENT_LENGTH = 10  # REMOVED: Unused constant from old rope segment system
# GRAVITY = 0.5  # REMOVED: Unused constant
# speed_factor = .5  # REMOVED: Unused constant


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

# grappling_hook = GrapplingHook()  # REMOVED: Old grappling implementation
grappling_hook = SimpleGrapplingHook()  # NEW: Simple grappling hook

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

    # if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # REMOVED: Old grappling hook throwing
    #     mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
    #     grappling_hook.throw_hook(P1.pos, mouse_pos)
    
    # NEW: Simple grappling hook throwing
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
        grappling_hook.throw(P1.pos, mouse_pos)
            
  screen.fill("white")

  draw_lives_text(screen, width, height, P1.lives)

  # # REMOVED: Old grappling hook throwing logic
  # if grappling_hook.is_throwing:
  #   if grappling_hook.update_hook_throwing(platforms, P1.pos):
  #     # Hook attached
  #     P1.is_grappled = True

  # # REMOVED: Old rope length adjustment when grappled
  # pressed_keys = pygame.key.get_pressed()
  # if P1.is_grappled and grappling_hook.is_active:
  #   if pressed_keys[pygame.K_w]:
  #     # Shorten rope
  #     grappling_hook.adjust_rope_length(-1, adjust_speed=2)
  #   elif pressed_keys[pygame.K_s]:
  #     # Lengthen rope
  #     grappling_hook.adjust_rope_length(1, adjust_speed=2)
  #   
  #   # Release hook with space
  #   if pressed_keys[pygame.K_SPACE]:
  #     P1.is_grappled = False
  #     P1.vel.y = -10  # Jump off rope
  #     grappling_hook.release_hook()

  # NEW: Update grappling hook (handles throwing projectile)
  if grappling_hook.update(P1, platforms):
    # Hook just attached
    P1.is_grappled = True

  # NEW: Handle rope length adjustment and release
  pressed_keys = pygame.key.get_pressed()
  if P1.is_grappled and grappling_hook.active:
    if pressed_keys[pygame.K_w]:
      # Shorten rope
      grappling_hook.adjust_rope_length(-1, speed=3)
    elif pressed_keys[pygame.K_s]:
      # Lengthen rope
      grappling_hook.adjust_rope_length(1, speed=3)
    
    # Release hook with space
    if pressed_keys[pygame.K_SPACE]:
      P1.is_grappled = False
      P1.vel.y = -10  # Jump off rope
      grappling_hook.release()

  P1.move(ACC, FRIC, width, screen)

  # # REMOVED: Old swinging physics
  # if P1.is_grappled and grappling_hook.is_active:
  #   grappling_hook.update_player_swing(P1)

  # NEW: Apply swing constraint after player movement
  if P1.is_grappled and grappling_hook.active:
    grappling_hook.constrain_player(P1)

  # # REMOVED: Old grappling hook drawing
  # grappling_hook.draw(screen, P1.pos)

  # NEW: Draw grappling hook
  grappling_hook.draw(screen, P1.pos)

  is_jumping = P1.handle_collision(platforms, deathboxSprite)

  playerSprites.draw(screen)
  theDeathBox.draw_platform(screen)
  draw_arm(screen, P1.pos, armImage, P1.direction)   

  for platform in platforms:
    platform.draw_platform(screen)

  pygame.display.flip()
  clock.tick(120)

pygame.quit()