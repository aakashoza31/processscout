import sand3d as s3d

HALF_WIDTH = 89.5
WIDTH = 2.0 * HALF_WIDTH
HEIGHT = 98.89
DEPTH = 45.0
RIB_HEIGHT = 3.0
RIB_DEPTH = 3.0
SLOT_HALF_WIDTH = 26.0
SLOT_BOTTOM = 66.09
SLOT_TOP = 83.09
SLOT_DEPTH = 1.0
HOLE_X = 71.5
HOLE_Y = 18.0
HOLE_RADIUS = 15.0
SMALL_HOLE_RADIUS = 1.65
HOLE_DEPTH = 25.0
CHAMFER_WIDTH = 2.0

body = s3d.at(s3d.box("Main wall", WIDTH, HEIGHT, DEPTH), y=HEIGHT / 2)
rail = s3d.at(s3d.box("Upper rail", WIDTH, RIB_HEIGHT, RIB_DEPTH), y=HEIGHT - RIB_HEIGHT / 2, z=DEPTH)
s3d.join(body, rail)
s3d.pocket(body, s3d.rect(2 * SLOT_HALF_WIDTH, SLOT_TOP - SLOT_BOTTOM), depth=SLOT_DEPTH, on=s3d.Frame((0, (SLOT_BOTTOM + SLOT_TOP) / 2, 0)))
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=[s3d.Frame((-HOLE_X, HOLE_Y, DEPTH)), s3d.Frame((HOLE_X, HOLE_Y, DEPTH))])
s3d.hole(body, 2 * SMALL_HOLE_RADIUS, on=[s3d.Frame((-HOLE_X, HOLE_Y, 0)), s3d.Frame((HOLE_X, HOLE_Y, 0))])
s3d.chamfer(body, CHAMFER_WIDTH, angle=30)
