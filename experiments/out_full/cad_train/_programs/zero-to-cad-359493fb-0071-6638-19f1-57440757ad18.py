import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
RIDGE_BASE_WIDTH = 10.0
RIDGE_HEIGHT = 8.0
RIDGE_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 30.0
CHAMFER_DISTANCE = 2.0
POCKET_LENGTH = 20.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 3.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
RIB_MARGIN = 5.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(-25, -10), (-25, 20), (5, -10), (5, 20)])
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("bottom"))
slots = s3d.at(s3d.box("Slot", SLOT_LENGTH, PLATE_THICKNESS * 2, SLOT_WIDTH), on=[s3d.Frame((0, -22.5, 1)), s3d.Frame((0, 22.5, 1))])
s3d.cut(plate, slots)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, PLATE_LENGTH - 2 * RIB_MARGIN, RIB_HEIGHT), on=[s3d.Frame((0, -8, -2)), s3d.Frame((0, 4, -2)), s3d.Frame((0, 16, -2))])
s3d.join(plate, ribs)
ridge_profile = s3d.poly([(-RIDGE_BASE_WIDTH / 2, 0), (RIDGE_BASE_WIDTH / 2, 0), (0, RIDGE_HEIGHT)], fillet=RIDGE_FILLET_RADIUS)
ridge = s3d.extrude("Ridge", ridge_profile, PLATE_LENGTH, on=s3d.Frame((5, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(plate, ridge)
