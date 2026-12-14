import sand3d as s3d

SIDE = 56.8
HEIGHT = 32.0
WALL = 2.5
HOLE_RADIUS = 1.5
HOLE_SPACING = 6.0
HOLE_EDGE_OFFSET = 28.4

INNER_SIDE = SIDE - 2 * WALL
INNER_HEIGHT = HEIGHT - WALL

body = s3d.box("OpenBox", SIDE, SIDE, HEIGHT)
cavity = s3d.at(s3d.box("Cavity", INNER_SIDE, INNER_SIDE, INNER_HEIGHT + WALL), z=WALL / 2)
s3d.cut(body, cavity)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(-HOLE_SPACING / 2, -HOLE_EDGE_OFFSET), (HOLE_SPACING / 2, -HOLE_EDGE_OFFSET)], depth=HEIGHT)
