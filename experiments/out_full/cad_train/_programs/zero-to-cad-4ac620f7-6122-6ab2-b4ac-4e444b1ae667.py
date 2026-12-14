import sand3d as s3d

FLANGE_SIZE = 80.0
FLANGE_THICKNESS = 10.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 6.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = POCKET_DEPTH - 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 20.0
CHAMFER_DISTANCE = 2.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 5.0

opening_size = FLANGE_SIZE - 20
rib_y_length = FLANGE_SIZE - 2 * RIB_WIDTH
flange = s3d.at(s3d.extrude("flange", s3d.rect(FLANGE_SIZE, FLANGE_SIZE), FLANGE_THICKNESS), z=RIB_THICKNESS)
opening_tool = s3d.box("opening tool", opening_size, opening_size, FLANGE_THICKNESS + RIB_THICKNESS)
s3d.cut(flange, opening_tool)
s3d.chamfer(flange, CHAMFER_DISTANCE, edges="top")
rib_x = s3d.box("horizontal rib", FLANGE_SIZE, RIB_WIDTH, RIB_THICKNESS)
rib_y = s3d.box("vertical rib", RIB_WIDTH, rib_y_length, RIB_THICKNESS)
s3d.join(flange, rib_x, rib_y)