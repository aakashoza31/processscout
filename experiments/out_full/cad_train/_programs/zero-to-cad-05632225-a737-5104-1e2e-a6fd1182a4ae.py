import sand3d as s3d

OUTER_DIA = 90
INNER_DIA = 40
PLATE_THICKNESS = 8
SLOT_WIDTH = 8
SLOT_LENGTH = 30
RELIEF_WIDTH = 4
RELIEF_DEPTH = 2
HOLE_DIA = 6
HOLE_OFFSET = 20
BLIND_HOLE_DEPTH = 5

plate = s3d.cylinder("plate", OUTER_DIA, PLATE_THICKNESS)
s3d.hole(plate, INNER_DIA)
s3d.pocket(plate, s3d.circle(INNER_DIA + 2 * RELIEF_WIDTH), depth=RELIEF_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])