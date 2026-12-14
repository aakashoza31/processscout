import sand3d as s3d

GUARD_LENGTH = 80.0
GUARD_WIDTH = 50.0
GUARD_THICKNESS = 8.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 15.0
SLOT_DEPTH = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 0.5

plate = s3d.extrude("Guard", s3d.rect(GUARD_LENGTH / 2, GUARD_WIDTH, r=FILLET_RADIUS), GUARD_THICKNESS)
plate = s3d.at(plate, x=GUARD_LENGTH / 4)
s3d.chamfer(plate, CHAMFER_DIST, edges="top", angle=30)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), depth=SLOT_DEPTH + CHAMFER_DIST, on=plate.face("bottom").move(x=GUARD_LENGTH / 8))