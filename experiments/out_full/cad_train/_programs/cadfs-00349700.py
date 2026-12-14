import sand3d as s3d

HALF_WIDTH = 36.576
HALF_LENGTH = 76.454
CORNER_RADIUS = 8.89
THICKNESS = 2.54
MAIN_HOLE_CENTER_Y = 52.004
MAIN_HOLE_RADIUS = 11.75
SMALL_THROUGH_X = 17.018
SMALL_THROUGH_Y = 73.406
SMALL_THROUGH_RADIUS = 1.0
RECESS_RADIUS = 1.6
RECESS_DEPTH = 1.2
RECESS_PAIR_X = 22.276
RECESS_PAIR_Y = -62.154
RECESS_TOP_X = 19.736
RECESS_TOP_Y = 59.614
CENTRAL_RECESS_RADIUS = 2.794
CENTRAL_RECESS_Y = 61.214
CENTRAL_RECESS_DEPTH = 1.27
BEVEL_WIDTH = 0.45

plate = s3d.extrude("plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH, r=CORNER_RADIUS), THICKNESS)
s3d.chamfer(plate, BEVEL_WIDTH, edges="top", angle=45)
s3d.chamfer(plate, BEVEL_WIDTH, edges="bottom", angle=45)
s3d.hole(plate, 2 * MAIN_HOLE_RADIUS, on=(0, MAIN_HOLE_CENTER_Y))
s3d.hole(plate, 2 * SMALL_THROUGH_RADIUS, on=(SMALL_THROUGH_X, SMALL_THROUGH_Y))
s3d.pocket(plate, s3d.circle(2 * RECESS_RADIUS), depth=RECESS_DEPTH, on=s3d.Frame((-RECESS_PAIR_X, RECESS_PAIR_Y, 0), normal=(0, 0, -1)))
s3d.pocket(plate, s3d.circle(2 * RECESS_RADIUS), depth=RECESS_DEPTH, on=s3d.Frame((RECESS_PAIR_X, RECESS_PAIR_Y, 0), normal=(0, 0, -1)))
s3d.pocket(plate, s3d.circle(2 * RECESS_RADIUS), depth=RECESS_DEPTH, on=s3d.Frame((RECESS_TOP_X, RECESS_TOP_Y, 0), normal=(0, 0, -1)))
s3d.pocket(plate, s3d.circle(2 * RECESS_RADIUS), depth=RECESS_DEPTH, on=s3d.Frame((-RECESS_TOP_X, RECESS_TOP_Y, 0), normal=(0, 0, -1)))
s3d.pocket(plate, s3d.circle(2 * CENTRAL_RECESS_RADIUS), depth=CENTRAL_RECESS_DEPTH, on=s3d.Frame((0, CENTRAL_RECESS_Y, 0), normal=(0, 0, -1)))