import turtle
import math
import random
import time

# ==========================================
# ✏️ CUSTOMIZE THIS WITH HER NAME
# ==========================================
HER_NAME = "MY LOVE"
# ==========================================

# Setup Screen
screen = turtle.Screen()
screen.setup(width=1000, height=700)
screen.bgcolor("#0a0212")  # Deep romantic midnight sky
screen.title(f"Happy Birthday, {HER_NAME}! ❤️")
screen.tracer(0)  # Disable automatic drawing for smooth animation control

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

# Helper function to clear and redraw screen elements
def create_writer():
    t = turtle.Turtle()
    t.hideturtle()
    t.penup()
    return t

writer = create_writer()

# Pre-generate random glowing stars
stars = [
    (random.randint(-480, 480), random.randint(-330, 330), random.uniform(1, 3))
    for _ in range(100)
]

def draw_stars():
    pen.clear()
    for x, y, size in stars:
        pen.penup()
        pen.goto(x, y)
        pen.pendown()
        pen.color("#ffffff" if random.random() > 0.3 else "#ffe6f2")
        pen.dot(size)

# Draw Heart Shape
def draw_heart(x, y, scale=1.0, color="#ff4d6d"):
    pen.penup()
    pen.goto(x, y)
    pen.setheading(0)
    pen.color(color)
    pen.begin_fill()
    pen.left(140)
    pen.forward(80 * scale)
    
    # Heart curves
    for _ in range(200):
        pen.right(1)
        pen.forward(0.7 * scale)
        
    pen.left(120)
    
    for _ in range(200):
        pen.right(1)
        pen.forward(0.7 * scale)
        
    pen.forward(80 * scale)
    pen.end_fill()

# Typewriter text effect
def type_text(text, x, y, font_size, color, delay=0.03):
    writer.goto(x, y)
    writer.color(color)
    current_text = ""
    for char in text:
        current_text += char
        writer.clear()
        writer.write(current_text, align="center", font=("Arial", font_size, "bold"))
        screen.update()
        time.sleep(delay)

# Fireworks particle effect
def create_fireworks(x, y, color):
    particles = []
    num_particles = 24
    for i in range(num_particles):
        angle = (360 / num_particles) * i
        rad = math.radians(angle)
        speed = random.uniform(3, 8)
        particles.append({
            'x': x, 'y': y,
            'vx': math.cos(rad) * speed,
            'vy': math.sin(rad) * speed,
            'color': color,
            'life': random.randint(15, 25)
        })
    return particles

# --- ANIMATION SEQUENCE ---

# Step 1: Draw Twinkling Background & Title (0 - 5 sec)
draw_stars()
screen.update()

type_text(f"Happy Birthday, {HER_NAME}! ❤️", 0, 180, 26, "#fff0f5", delay=0.05)
time.sleep(1)

# Step 2: Draw Central Blooming Heart (5 - 8 sec)
draw_heart(0, -30, scale=1.0, color="#ff4d6d")
screen.update()
time.sleep(1)

# Step 3: Type Heartfelt Message (8 - 18 sec)
msg_line1 = "Happy Birthday to someone who means so much to me."
msg_line2 = "I hope your day is filled with happiness, beautiful moments,"
msg_line3 = "endless smiles, and everything your heart wishes for."
msg_line4 = "You are deeply loved & cherished today and always! ✨"
msg_line5 = "I LOVE YOU MUCH HRIDIYA "
type_text(msg_line1, 0, -160, 13, "#cce8ff", delay=0.03)
type_text(msg_line2, 0, -185, 13, "#ffccd5", delay=0.03)
type_text(msg_line3, 0, -210, 13, "#ffccd5", delay=0.03)
type_text(msg_line4, 0, -240, 14, "#ffb3c1", delay=0.04)

time.sleep(1.5)

# Step 4: Finale Animated Fireworks Display (18 - 30 sec)
firework_colors = ["#ff007f", "#ffb3c1", "#ffd166", "#06d6a0", "#118ab2", "#e0aaff"]
fireworks = []

# Trigger fireworks bursts over time
for step in range(120):
    if step % 15 == 0:
        fx = random.randint(-350, 350)
        fy = random.randint(-50, 250)
        fcolor = random.choice(firework_colors)
        fireworks.extend(create_fireworks(fx, fy, fcolor))

    # Animate active firework particles
    pen.clear()
    draw_stars()
    draw_heart(0, -30, scale=1.0, color="#ff4d6d")

    active_particles = []
    for p in fireworks:
        p['x'] += p['vx']
        p['y'] += p['vy']
        p['life'] -= 1

        if p['life'] > 0:
            pen.penup()
            pen.goto(p['x'], p['y'])
            pen.pendown()
            pen.color(p['color'])
            pen.dot(4)
            active_particles.append(p)

    fireworks = active_particles
    screen.update()
    time.sleep(0.04)

# Final Love Message
writer.clear()
type_text("I LOVE YOU ❤️", 0, 40, 28, "#ffffff", delay=0.05)
type_text("HAPPY BIRTHDAY 🎂✨", 0, -20, 24, "#ffd166", delay=0.05)

type_text("(Click anywhere to close)", 0, -290, 10, "#888888", delay=0.01)

screen.exitonclick()