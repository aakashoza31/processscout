import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
CORNER_RADIUS = 8.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
HEX_RADIUS = 12.0
HEX_DEPTH = 3.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 20.0
CHAMFER_SIZE = 1.0
RIB_CUT_WIDTH = 10.0
RIB_CUT_DEPTH = 2.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
rebate_x = s3d.at(s3d.box("Underside rib X", PLATE_LENGTH - 2 * CORNER_RADIUS, RIB_CUT_WIDTH, RIB_CUT_DEPTH), z=0)
rebate_y = s3d.at(s3d.box("Underside rib Y", PLATE_WIDTH - 2 * CORNER_RADIUS, RIB_CUT_WIDTH, RIB_CUT_DEPTH), rx=0, rz=90, z=0)
s3d.cut(plate, rebate_x, rebate_y)