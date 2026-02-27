import jkrc
import math
import subprocess
import os

# --- 1. Connect to robot ---
robot = jkrc.RC("10.5.5.100")  # Replace with your robot's IP
robot.login()
robot.power_on()
robot.enable_robot()
print("robot ready")

# --- 2. Define Point A (from your image) ---
# Convert degrees to radians for Rx, Ry, Rz
point_A = [
    176.585,    # X (mm)
    139.883,    # Y (mm)
    160.139,    # Z (mm)
    math.radians(-177.152),  # RX
    math.radians(2.098),     # RY
    math.radians(62.249)     # RZ
]

# --- 3. Define Point B (destination) ---
# Example: move 100 mm in X direction
point_B = [
    178.871,    # X + 100 mm
    126.485,
    192.482,
    math.radians(-177.152),
    math.radians(2.098),
    math.radians(62.249)
]

# --- 4. Move to Point A first (starting position) ---
print("Moving to Point A...")
robot.linear_move(point_A, 0, True, 100)
print("Reached Point A")

# --- 5. Move to Point B ---
print("Moving to Point B...")
robot.linear_move(point_B, 0, True, 100)
print("Reached Point B")



# Change working directory to the script folder
os.chdir(r"C:\Users\Dell\Desktop\elisasoftwarepythonscript")

# Path to Python in the virtual environment
venv_python = r"C:\Users\Dell\Desktop\elisasoftwarepythonscript\.venv\Scripts\python.exe"

# Run the main.py script
subprocess.run([venv_python, "main.py"])


# --- 6. Finish ---
robot.disable_robot()

robot.logout()

print("Done")