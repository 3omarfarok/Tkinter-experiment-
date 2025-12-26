import tkinter as tk
import random

# Create the main window
root = tk.Tk()
root.title("Wow Factor! Moving Circles")
root.geometry("800x600")
root.config(bg='black')

# Circle parameters
circle_radius = 30
num_circles = 5

# Colors for the circles
colors = ['red', 'blue', 'green', 'yellow', 'purple', 'cyan', 'magenta']

# Create a canvas to draw circles
canvas = tk.Canvas(root, width=800, height=600, bg='black')
canvas.pack()

# Circle objects
circles = []

# Create a circle
def create_circle():
    x = random.randint(circle_radius, 800 - circle_radius)
    y = random.randint(circle_radius, 600 - circle_radius)
    color = random.choice(colors)
    circle = canvas.create_oval(x-circle_radius, y-circle_radius, x+circle_radius, y+circle_radius, fill=color, outline="")
    circles.append(circle)

# Move the circles
def move_circles():
    for circle in circles:
        # Get the current position of the circle
        x1, y1, x2, y2 = canvas.coords(circle)

        # Calculate the next position (randomly)
        dx = random.randint(-10, 10)
        dy = random.randint(-10, 10)

        # Move the circle
        canvas.move(circle, dx, dy)

        # Change the color randomly
        canvas.itemconfig(circle, fill=random.choice(colors))

        # Check if the circle hits the boundaries, and change direction if so
        if x1 <= 0 or x2 >= 800:
            dx = -dx
        if y1 <= 0 or y2 >= 600:
            dy = -dy

    # Repeat the animation
    root.after(50, move_circles)

# Initialize the circles
for _ in range(num_circles):
    create_circle()

# Start moving the circles
move_circles()

# Run the application
root.mainloop()
