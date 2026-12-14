import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_MARGIN = 8.0
FRAME_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 5.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
RIB_THICKNESS = 3.0
CHAMFER_SIZE = 0.8

rib_width = BASE_WIDTH - 2 * FRAME_MARGIN
rib_total_height = BASE_THICKNESS + FRAME_HEIGHT
base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=45)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(HOLE_OFFSET_X, HOLE_OFFSET_Y), (-HOLE_OFFSET_X, -HOLE_OFFSET_Y)])
rib = s3d.at(s3d.box("rib", rib_width, RIB_THICKNESS, rib_total_height), z=rib_total_height / 2)
