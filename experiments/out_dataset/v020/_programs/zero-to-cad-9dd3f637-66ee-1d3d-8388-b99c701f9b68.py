import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 30.0
THICKNESS = 6.0
GROOVE_WIDTH = 30.0
GROOVE_DEPTH = 2.0
GROOVE_FILLET_RADIUS = 0.5
HOLE_DIAMETER = 6.0
HOLE_OFFSET_Y = 0.0

plate = s3d.extrude("Plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), THICKNESS)
groove = s3d.rect(GROOVE_WIDTH, GROOVE_DEPTH, r=GROOVE_FILLET_RADIUS)
s3d.pocket(plate, groove, depth=GROOVE_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=(0, HOLE_OFFSET_Y))