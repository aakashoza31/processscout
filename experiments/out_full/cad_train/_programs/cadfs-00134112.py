import sand3d as s3d

WIDTH = 25.4
HEIGHT = 76.2
DEPTH = 12.7
WALL_THICKNESS = 2.54
HOLE_X = 11.07
HOLE_Y = 36.47
HOLE_RADIUS = 1.33

body = s3d.box("Perforated shell", WIDTH, HEIGHT, DEPTH)
cavity = s3d.box("Interior", WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS, DEPTH - WALL_THICKNESS)
cavity = s3d.at(cavity, z=0)
body = s3d.cut(body, cavity)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))