import sand3d as s3d

WIDTH = 304.8
HEIGHT = 228.6
DEPTH = 101.6
OFFSET = 25.4
WALL = 5.08

shell = s3d.box("Shell", WIDTH, HEIGHT, DEPTH)
s3d.cut(shell, s3d.at(s3d.box("Cavity", WIDTH - 2 * WALL, HEIGHT - WALL, DEPTH - 2 * WALL), y=-WALL / 2, z=WALL))