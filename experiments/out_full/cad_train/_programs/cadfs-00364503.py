import sand3d as s3d

WIDTH = 78.0
HEIGHT = 93.0
DEPTH = 163.0
WALL = 2.5
OPENING_DEPTH = 25.0

shell = s3d.box("Shell", WIDTH, DEPTH, HEIGHT)
cavity_depth = DEPTH - WALL
cavity_width = WIDTH - 2.0 * WALL
cavity_height = HEIGHT - 2.0 * WALL
cavity = s3d.at(s3d.box("Cavity", cavity_width, cavity_depth, cavity_height), y=-DEPTH / 2.0 + cavity_depth / 2.0, z=WALL)
s3d.cut(shell, cavity)