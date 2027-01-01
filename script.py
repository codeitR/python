import math
import random
import shutil
import time


COLORS = (
    "\033[91m",
    "\033[93m",
    "\033[92m",
    "\033[96m",
    "\033[94m",
    "\033[95m",
)
RESET = "\033[0m"


def clear_screen():
    print("\033[H\033[2J", end="")


def fireworks(width, height):
    particles = []

    for _ in range(45):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(1.0, 3.5)
        particles.append(
            {
                "x": width // 2,
                "y": height // 2,
                "dx": speed * 1.8 * math.cos(angle),
                "dy": speed * math.sin(angle),
            }
        )

    for _ in range(14):
        clear_screen()
        canvas = [[" "] * width for _ in range(height)]

        for particle in particles:
            particle["x"] += particle["dx"]
            particle["y"] += particle["dy"]
            particle["dy"] += 0.15

            x = round(particle["x"])
            y = round(particle["y"])
            if 0 <= x < width and 0 <= y < height:
                canvas[y][x] = random.choice(("*", "+", "."))

        color = random.choice(COLORS)
        print(color + "\n".join("".join(row) for row in canvas) + RESET)
        time.sleep(0.08)


def main():
    size = shutil.get_terminal_size()
    width = min(max(40, size.columns), 100)
    height = max(12, size.lines - 4)

    clear_screen()
    title = "HAPPY NEW YEAR 2027!"
    for index in range(10):
        clear_screen()
        color = COLORS[index % len(COLORS)]
        print("\n" * (height // 3))
        print(color + title.center(width) + RESET)
        time.sleep(0.12)

    for _ in range(8):
        fireworks(width, height)
        time.sleep(0.15)

    clear_screen()
    print("\n" * (height // 3))
    print("\033[93m" + "HAPPY NEW YEAR 2027!".center(width) + RESET)
    print("\033[96m" + "Wishing you a bright and happy year!".center(width) + RESET)


if __name__ == "__main__":
    main()