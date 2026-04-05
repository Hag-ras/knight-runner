import pgzrun
from pgzhelper import *
import random
import time
from hero import Hero


WIDTH = 800
HEIGHT = 600

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (71, 34, 18)
RED = (212, 47, 47)
GREEN = (0, 255, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

game_started = False
game_over = False
game_paused = False
game_won = False
score = 0
sound_on = True
velocity = 0
gravity = 1
start_time = 0

class Button:
    def __init__(self, text, x, y, w, h, callback):
        self.text = text
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.callback = callback
        self.hovered = False
        
    def draw(self):
        left = self.x - self.w//2
        top = self.y - self.h//2
        color = DARK_GRAY if self.hovered else GRAY
        screen.draw.filled_rect(Rect(left, top, self.w, self.h), color)
        screen.draw.rect(Rect(left, top, self.w, self.h), WHITE)
        screen.draw.text(self.text, center=(self.x, self.y), color=WHITE, fontsize=30)
    
    def check_hover(self, pos):
        left = self.x - self.w//2
        top = self.y - self.h//2
        self.hovered = Rect(left, top, self.w, self.h).collidepoint(pos)
    
    def check_click(self, pos):
        left = self.x - self.w//2
        top = self.y - self.h//2
        if Rect(left, top, self.w, self.h).collidepoint(pos):
            self.callback()

# Create game objects
background = Actor('house2')
background.pos = (400, 260)
background.scale = 0.5  

moon = Actor('moon')
moon.pos = (700, 100)
moon.scale = 0.3

# hero
hero_actor = Actor('run__000')
hero_actor.pos = (70, 500)
hero = Hero(hero_actor, ['run__000', 'run__001', 'run__002', 'run__003', 
                         'run__004', 'run__005', 'run__006', 'run__007'], 25)

# bat
bat_actor = Actor('bat')
bat_actor.pos = (400, 200)
bat_actor.scale = 0.5
bat = Hero(bat_actor, ['bat', 'bat_fly'], 10)

# spikes
spikes = Actor('spikes')
spikes.pos = (800, 530)
spikes.scale = 0.3

# gold
gold = Actor('coingold')
gold.pos = (random.randint(800, 1500), random.randint(200, 350))
gold.scale = 1.5

def reset_game():
    global game_started, game_over, game_paused, score, velocity, game_won, start_time
    game_started = True
    game_over = False
    game_paused = False
    game_won = False
    score = 0
    velocity = 0
    start_time = time.time()
    hero.pos = (70, 500)
    bat.pos = (400, 200)
    spikes.pos = (800, 540)
    gold.pos = (random.randint(800, 1500), random.randint(200, 350))
    if sound_on:
        music.play("gamemusic")

def quit_game():
    exit()

def toggle_sound():
    global sound_on
    sound_on = not sound_on
    if sound_on:
        music.unpause()
    else:
        music.pause()

def pause_game():
    global game_paused
    game_paused = True
    music.pause()

def resume_game():
    global game_paused
    game_paused = False
    if sound_on:
        music.unpause()

def play_again():
    reset_game()

# Create buttons
start_btn = Button("START", 400, 250, 200, 60, reset_game)
sound_btn = Button("SOUND ON", 400, 330, 200, 60, toggle_sound)
quit_btn = Button("QUIT", 400, 410, 200, 60, quit_game)
resume_btn = Button("RESUME", 400, 250, 200, 60, resume_game)
replay_btn = Button("PLAY AGAIN", 400, 350, 200, 60, reset_game)
win_again_btn = Button("PLAY AGAIN", 400, 450, 200, 60, play_again)
win_quit_btn = Button("QUIT", 400, 530, 200, 60, quit_game)

def update():
    global velocity, score, game_over, game_won
    
    if not game_started or game_over or game_paused or game_won:
        return
    
    if time.time() - start_time >= 60:
        game_won = True
        music.stop()
        if sound_on:
            music.play("winmusic")  # Play win music
        return
    
    hero.animate()
    bat.animate()
    
    # Hero jump
    if keyboard[keys.SPACE] and hero.y == 500:
        velocity = -20
    hero.y += velocity
    velocity += gravity
    if hero.y > 500:
        velocity = 0
        hero.y = 500
    
    # Move objects
    bat.x -= 15
    spikes.x -= 10
    gold.x -= 10
    
    # Respawn objects
    if bat.x < -50:
        bat.x = random.randint(900, 1200)
        bat.y = random.randint(200, 300)
    if spikes.x < -50:
        spikes.x = WIDTH + random.randint(1200, 3000)
    if gold.x < -50:
        gold.x = random.randint(900, 1500)
        gold.y = random.randint(200, 350)
    
    # Collisions 
    if hero.actor.colliderect(bat.actor) or hero.actor.colliderect(spikes):
        if sound_on:
            sounds.lose.play()
            music.stop()
        game_over = True
    
    # Collect gold
    if hero.actor.colliderect(gold):
        score += 15
        if sound_on:
            sounds.collect.play()
        gold.x = random.randint(900, 1500)
        gold.y = random.randint(200, 350)

def on_mouse_move(pos):
    if not game_started:
        start_btn.check_hover(pos)
        sound_btn.check_hover(pos)
        quit_btn.check_hover(pos)
    elif game_paused:
        resume_btn.check_hover(pos)
        sound_btn.check_hover(pos)
        quit_btn.check_hover(pos)
    elif game_over:
        replay_btn.check_hover(pos)
    elif game_won:
        win_again_btn.check_hover(pos)
        win_quit_btn.check_hover(pos)

def on_mouse_down(pos, button):
    if button != mouse.LEFT:
        return
    if not game_started:
        start_btn.check_click(pos)
        sound_btn.check_click(pos)
        quit_btn.check_click(pos)
    elif game_paused:
        resume_btn.check_click(pos)
        sound_btn.check_click(pos)
        quit_btn.check_click(pos)
    elif game_over:
        replay_btn.check_click(pos)
    elif game_won:
        win_again_btn.check_click(pos)
        win_quit_btn.check_click(pos)
    
    # Menu button during gameplay
    if game_started and not game_over and not game_paused and not game_won:
        menu_rect = Rect(700, 10, 90, 40)
        if menu_rect.collidepoint(pos):
            pause_game()

def on_key_down(key):
    global game_paused
    if game_started and not game_over and not game_paused and not game_won and key == keys.ESCAPE:
        game_paused = True
        music.pause()

def draw():
    screen.clear()
    
    # Main menu
    if not game_started:
        screen.draw.text('KNIGHT RUNNER', center=(400, 150), color=WHITE, fontsize=60)
        start_btn.draw()
        sound_btn.text = "SOUND ON" if sound_on else "SOUND OFF"
        sound_btn.draw()
        quit_btn.draw()
        screen.draw.text('Press SPACE to jump', center=(400, 520), color=WHITE, fontsize=25)
        screen.draw.text('Press ESC to pause', center=(400, 550), color=WHITE, fontsize=25)
        screen.draw.text('Survive 1 minute to win!', center=(400, 490), color=GREEN, fontsize=25)
        return
    
    # Win Screen
    if game_won:
        screen.fill(BLACK)
        screen.draw.text('YOU WIN!', center=(400, 150), color=GREEN, fontsize=80)
        screen.draw.text(f'Final Score: {score}', center=(400, 250), color=WHITE, fontsize=50)
        screen.draw.text('You survived 1 minute!', center=(400, 330), color=WHITE, fontsize=30)
        win_again_btn.draw()
        win_quit_btn.draw()
        return
    
    # Game Over
    if game_over:
        screen.fill(BLACK)
        screen.draw.text('GAME OVER', center=(400, 200), color=RED, fontsize=80)
        screen.draw.text(f'Score: {score}', center=(400, 280), color=WHITE, fontsize=50)
        replay_btn.draw()
        return
    
    # Game world
    screen.draw.filled_rect(Rect(0, 0, 800, 500), BLACK)
    screen.draw.filled_rect(Rect(0, 500, 800, 100), BROWN)
    background.draw()
    moon.draw()
    bat.draw()
    hero.draw()
    gold.draw()
    spikes.draw()
    screen.draw.text(f'Score: {score}', (10, 10), color=WHITE, fontsize=40)
    
    # Timer - FIXED to 60 seconds
    remaining = max(0, 60 - int(time.time() - start_time))
    screen.draw.text(f'Time: {remaining}s', center=(400, 30), color=WHITE, fontsize=30)
    
    # Menu button
    screen.draw.filled_rect(Rect(700, 10, 90, 40), GRAY)
    screen.draw.rect(Rect(700, 10, 90, 40), WHITE)
    screen.draw.text("MENU", center=(745, 30), color=WHITE, fontsize=25)
    
    # Pause menu
    if game_paused:
        screen.draw.filled_rect(Rect(0, 0, 800, 600), (0, 0, 0, 150))
        screen.draw.text('PAUSED', center=(400, 150), color=WHITE, fontsize=60)
        resume_btn.draw()
        sound_btn.text = "SOUND ON" if sound_on else "SOUND OFF"
        sound_btn.draw()
        quit_btn.draw()

pgzrun.go()