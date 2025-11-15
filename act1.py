import tkinter as tk

# Create the main window
window = tk.Tk()
window.title("Game Screen")
window.geometry("400x400")

# Create a canvas to draw shapes
canvas = tk.Canvas(window, width=400, height=400, bg="lightblue")
canvas.pack()

# Draw a rectangle (x1, y1, x2, y2)
canvas.create_rectangle(100, 100, 300, 200, fill="green", outline="black")

# Add text inside the rectangle
canvas.create_text(200, 150, text="Welcome to the Game!", font=("Arial", 14), fill="white")

# Run the app
window.mainloop()
