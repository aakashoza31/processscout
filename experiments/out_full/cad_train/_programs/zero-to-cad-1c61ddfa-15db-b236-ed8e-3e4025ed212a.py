import sand3d as s3d

OVERALL_SIZE = 80.0
THICKNESS = 6.0
POCKET_SIZE = 40.0
POCKET_DEPTH = 3.0
THROUGH_HOLE_DIA = 6.0
VENT_CUT_HEIGHT = 30.0
VENT_CUT_OFFSET = 2.0
CHAMFER_SIZE = 1.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_OFFSET = 15.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0

plate = s3d.box("Plate", OVERALL_SIZE, OVERALL_SIZE, THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_SIZE, POCKET_SIZE), depth=POCKET_DEPTH, on=plate.face("bottom"))
s3d.hole(plate, THROUGH_HOLE_DIA)
corner_offset = OVERALL_SIZE / 2 - MOUNTING_HOLE_OFFSET
s3d.hole(plate, MOUNTING_HOLE_DIA, on=s3d.grid(2, 2, 2 * corner_offset, 2 * corner_offset))
s3d.chamfer(plate, CHAMFER_SIZE)
vent_depth = THICKNESS
vent_x = s3d.box("X vent cutter", vent_depth, 2 * VENT_CUT_OFFSET, VENT_CUT_HEIGHT)
vent_x = s3d.at(vent_x, x=OVERALL_SIZE / 2 - vent_depth / 2, z=THICKNESS / 2 - VENT_CUT_HEIGHT / 2)
vent_x_other = s3d.at(s3d.copy(vent_x), x=-(OVERALL_SIZE / 2 - vent_depth / 2))
vent_y = s3d.box("Y vent cutter", 2 * VENT_CUT_OFFSET, vent_depth, VENT_CUT_HEIGHT)
vent_y = s3d.at(vent_y, y=OVERALL_SIZE / 2 - vent_depth / 2, z=THICKNESS / 2 - VENT_CUT_HEIGHT / 2)
vent_y_other = s3d.at(s3d.copy(vent_y), y=-(OVERALL_SIZE / 2 - vent_depth / 2))
s3d.cut(plate, vent_x, vent_x_other, vent_y, vent_y_other)
s3d.delete(vent_x)
s3d.delete(vent_x_other)
s3d.delete(vent_y)
s3d.delete(vent_y_other)