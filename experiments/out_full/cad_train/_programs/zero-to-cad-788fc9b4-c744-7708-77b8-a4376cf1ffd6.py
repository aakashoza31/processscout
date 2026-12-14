import sand3d as s3d

ARM_LENGTH = 80.0
BIG_RADIUS = 20.0
SMALL_RADIUS = 8.0
FLANGE_WIDTH = 6.0
FLANGE_HEIGHT = 8.0
COUNTERBORE_RADIUS = 5.0
COUNTERBORE_DEPTH = 6.0
MID_HOLE_RADIUS = 4.0
MID_HOLE_DEPTH = 6.0
CHAMFER_DIST = 0.8
SIDE_TAB_WIDTH = 10.0
SIDE_TAB_HEIGHT = 6.0
SIDE_TAB_DEPTH = 2.0
SAFETY_WIDTH = 12.0
SAFETY_HEIGHT = 4.0
SAFETY_DEPTH = 2.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 30.0

body = s3d.cylinder("arm", BIG_RADIUS * 2, ARM_LENGTH)
flange = s3d.cylinder("flange", (BIG_RADIUS + FLANGE_WIDTH) * 2, FLANGE_HEIGHT)
s3d.join(body, flange)
s3d.hole(body, COUNTERBORE_RADIUS * 2, depth=COUNTERBORE_DEPTH)
side_tool = s3d.box("side tab cutter", SIDE_TAB_DEPTH + FLANGE_WIDTH, SIDE_TAB_WIDTH, SIDE_TAB_HEIGHT)
side_tool = s3d.at(side_tool, x=BIG_RADIUS - SIDE_TAB_DEPTH / 2, z=FLANGE_HEIGHT / 2)
s3d.cut(body, side_tool)
safety_tool = s3d.box("safety cutter", SAFETY_DEPTH + FLANGE_WIDTH, SAFETY_WIDTH - 2 * CHAMFER_DIST, SAFETY_HEIGHT)
safety_tool = s3d.at(safety_tool, x=BIG_RADIUS - SAFETY_DEPTH / 2, z=FLANGE_HEIGHT + SAFETY_HEIGHT / 2)
s3d.cut(body, safety_tool)
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=RIB_WIDTH / 2, z=RIB_HEIGHT / 2 + 10.0)
s3d.join(body, rib)
