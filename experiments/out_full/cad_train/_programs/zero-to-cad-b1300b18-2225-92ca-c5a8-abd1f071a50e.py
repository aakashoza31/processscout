import sand3d as s3d

LENGTH = 80.0
WIDTH = 60.0
HEIGHT = 30.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
TAP_DIAMETER = 5.0
TAP_DEPTH = 12.0
TAP_SPACING_X = 20.0
TAP_SPACING_Y = 20.0
NUM_TAPS_X = 3
NUM_TAPS_Y = 2
LUG_WIDTH = 12.0
LUG_HEIGHT = 8.0
LUG_THICKNESS = WALL_THICKNESS

body = s3d.extrude("enclosure", s3d.rect(LENGTH, WIDTH), HEIGHT)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS), HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.fillet(body, FILLET_RADIUS, edges="side")
s3d.chamfer(body, CHAMFER_DIST, edges="bottom")
s3d.hole(body, TAP_DIAMETER, depth=TAP_DEPTH, on=s3d.grid(NUM_TAPS_X, NUM_TAPS_Y, TAP_SPACING_X, TAP_SPACING_Y).turn(rx=180))
lug = s3d.at(s3d.box("side lug", LUG_THICKNESS, LUG_WIDTH, LUG_HEIGHT), x=LENGTH / 2 + LUG_THICKNESS / 2, z=HEIGHT / 2 - LUG_HEIGHT / 2)
s3d.join(body, lug)