import sand3d as s3d

OUTER_RADIUS = 25.4
THICKNESS = 2.54
RECESS_RADIUS = 23.97
RECESS_DEPTH = 2.286
HOLE_RADIUS = 0.65
HOLE_Y = 24.73
SEGMENTS = 192

plate = s3d.cylinder("Plate", OUTER_RADIUS * 2, THICKNESS)
s3d.pocket(plate, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_RADIUS * 2, on=(0, HOLE_Y))