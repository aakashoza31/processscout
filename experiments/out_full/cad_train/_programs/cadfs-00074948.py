import sand3d as s3d

OUTER_WIDTH = 101.6
OUTER_DEPTH = OUTER_WIDTH
HEIGHT = 38.1
WALL = 3.175
OUTER_CORNER_RADIUS = 6.35
INNER_CORNER_RADIUS = OUTER_CORNER_RADIUS - WALL
HOLE_DIAMETER = 12.7
HOLE_X = -31.43
HOLE_Y = 31.43
BEVEL_WIDTH = 0.35

body = s3d.extrude("Tray", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=OUTER_CORNER_RADIUS), HEIGHT)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(OUTER_WIDTH - 2 * WALL, OUTER_DEPTH - 2 * WALL, r=INNER_CORNER_RADIUS), HEIGHT), z=WALL)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, depth=WALL, on=(HOLE_X, HOLE_Y))
s3d.chamfer(body, BEVEL_WIDTH, edges="all", angle=30)
