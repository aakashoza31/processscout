import sand3d as s3d

WIDTH = 32.22
HEIGHT = 64.23
LENGTH = 240.284
WALL = 2.54
HOLE_RADIUS = 14.68
HOLE_DIAMETER = 2 * HOLE_RADIUS
HOLE_SPACING = 87.884
HOLE_CENTER_Y = 45.5 - (11.6 + 75.83) / 2
CHAMFER_WIDTH = 5.08

body = s3d.box("Part", WIDTH, HEIGHT, LENGTH)
cavity = s3d.box("Cavity", WIDTH, HEIGHT - 2 * WALL, LENGTH - 2 * WALL)
s3d.at(cavity, z=WALL)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_WIDTH, edges="bottom", angle=30)