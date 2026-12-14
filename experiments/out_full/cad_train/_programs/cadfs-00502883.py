import sand3d as s3d

WIDTH = 68.94
HEIGHT = 88.59
DEPTH = 25.4
WALL = 2.54

shell = s3d.box("Shell", WIDTH, HEIGHT, DEPTH)
cavity = s3d.box("cavity", WIDTH, HEIGHT - 2 * WALL, DEPTH)
cavity = s3d.at(cavity, x=WALL / 2, y=0, z=-WALL)
s3d.cut(shell, cavity)