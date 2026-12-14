import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 15.0
RIB_BASE = 30.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 2.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = -15.0
FILLET_RADIUS = 1.0
BACK_RIB_HEIGHT = 8.0
BACK_RIB_BASE = 20.0
BACK_RIB_OFFSET_X = 20.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 2.0
plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib = s3d.extrude("rib", s3d.poly([(0, -RIB_BASE / 2), (RIB_BASE / 2, 0), (0, RIB_BASE / 2)]), RIB_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.chamfer(rib, FILLET_RADIUS, edges="side", angle=60)
left = s3d.extrude("back rib left", s3d.poly([(-BACK_RIB_OFFSET_X, -BACK_RIB_BASE / 2), (-BACK_RIB_OFFSET_X + BACK_RIB_BASE / 2, 0), (-BACK_RIB_OFFSET_X, BACK_RIB_BASE / 2)]), BACK_RIB_HEIGHT)
left = s3d.at(left, z=-BACK_RIB_HEIGHT)
right = s3d.extrude("back rib right", s3d.poly([(BACK_RIB_OFFSET_X, -BACK_RIB_BASE / 2), (BACK_RIB_OFFSET_X + BACK_RIB_BASE / 2, 0), (BACK_RIB_OFFSET_X, BACK_RIB_BASE / 2)]), BACK_RIB_HEIGHT)
right = s3d.at(right, z=-BACK_RIB_HEIGHT)
s3d.join(plate, rib, left, right)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))