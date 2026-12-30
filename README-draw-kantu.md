# Kantu — Python Turtle Graphics

A lightweight Python graphics project that draws **Kantu**, a friendly cartoon cactus, using Python's built-in `turtle` module.

## Overview

Kantu is created with simple geometric shapes and reusable drawing functions. The illustration includes a green cactus character, expressive eyes and a smile, a red cap with a yellow pom-pom, decorative thorns, and a flower pot.

## Features

- **Character drawing:** Builds the cactus body and arms with thick, outlined strokes.
- **Facial details:** Adds eyes, pupils, highlights, and a smile.
- **Accessories:** Draws a red cap and yellow pom-pom.
- **Decorative elements:** Adds cactus thorns and a terracotta-colored pot.
- **Modular code:** Separates each drawing element into a dedicated function for readability and easier customization.

## Requirements

- Python 3
- Python's standard-library `turtle` module
- A desktop environment with graphical window support (Tkinter)

No third-party packages are required.

## Run the Project

1. Make sure Python 3 is installed.
2. Keep the script and terminal in the same project directory.
3. Run:

   ```bash
   python draw_kantu.py
   ```

   If your system uses the `python3` command:

   ```bash
   python3 draw_kantu.py
   ```

The Turtle graphics window will open and display the Kantu illustration. Close the window to finish the program.

## Project Structure

```text
.
├── draw_kantu.py
└── README.md
```

## Code Structure

| Function | Description |
|---|---|
| `my_goto(x, y)` | Moves the Turtle to a coordinate without drawing a connecting line. |
| `circle_at(x, y, r, color)` | Draws a filled circle at a specified center point. |
| `thick_line(points, width, color)` | Draws a thick, outlined line through a sequence of points. |
| `body()` | Creates the cactus body and arms. |
| `thorns()` | Adds decorative thorns to the cactus. |
| `face()` | Draws the character's eyes and smile. |
| `cap()` | Creates the red cap and yellow pom-pom. |
| `pot()` | Draws the flower pot. |
| `kantu()` | Combines the drawing elements and adds the character's name. |

## Customization

You can personalize the illustration by editing the following values in `draw_kantu.py`:

- **Colors:** Change the hexadecimal color values used by the drawing functions.
- **Dimensions:** Adjust coordinates, circle radii, and line widths.
- **Drawing speed:** Modify the value passed to `speed()` in the main section.
- **Window size:** Change the width and height passed to `setup()`.

## Troubleshooting

- **The graphics window does not appear:** Run the script in a desktop environment and ensure your Python installation includes Tkinter.
- **The `python` command is unavailable:** Try `python3`, or check that Python is correctly added to your system PATH.
- **The drawing closes immediately:** Run the script from a terminal so you can see any error messages.

## License

No license has been specified for this project. Add a license file if you plan to distribute the project and want to define permissions for reuse.

---

**Built with Python Turtle Graphics.**
