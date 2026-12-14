import sand3d as s3d

TOTAL_LENGTH = 80.0
ARM_WIDTH = 25.0
ARM_THICKNESS = 12.0
BASE_FILLET_RADIUS = 4.0
EDGE_CHAMFER = 1.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 6.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 8.0
HOLE_SPACING = 12.0
RIB_CUT_DEPTH = 3.0
RIB_THICKNESS = 4.0

body = s3d.extrude("Arm", s3d.rect(ARM_WIDTH, ARM_THICKNESS), TOTAL_LENGTH)
s3d.fillet(body, BASE_FILLET_RADIUS, edges="bottom")
s3d.chamfer(body, EDGE_CHAMFER, edges="side")
rib_offset = ARM_WIDTH / 2 - RIB_THICKNESS / 2 - EDGE_CHAMFER
rib_length = TOTAL_LENGTH - 20
rib_tool = s3d.box("Rib_Recess", RIB_THICKNESS, rib_length, RIB_CUT_DEPTH)
rib_tools = s3d.at(rib_tool, x=-rib_offset, z=TOTAL_LENGTH - RIB_CUT_DEPTH)
rib_tools = [rib_tools, s3d.at(s3d.copy(rib_tool), x=rib_offset, z=TOTAL_LENGTH - RIB_CUT_DEPTH)]
s3d.cut(body, rib_tools)
pocket_tool = s3d.box("Side_Pocket", POCKET_WIDTH, POCKET_DEPTH + 1, POCKET_LENGTH)
pocket_tool = s3d.at(pocket_tool, y=ARM_THICKNESS / 2 - POCKET_DEPTH + 0.5, z=TOTAL_LENGTH - POCKET_LENGTH / 2)
s3d.cut(body, pocket_tool)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING).move(z=TOTAL_LENGTH))