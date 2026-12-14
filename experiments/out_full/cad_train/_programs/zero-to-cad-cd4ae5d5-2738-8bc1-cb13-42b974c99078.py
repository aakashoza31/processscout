import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 8.0
CHAMFER_SIZE = 0.5
EDGE_MARGIN = 5.0
RIB_SPACING = 7.0
RIB_WIDTH = 4.0
RIB_HEIGHT = ARM_WIDTH - 2 * EDGE_MARGIN
RIB_DEPTH = 4.0
SLOT_WIDTH = HOLE_DIAMETER
SLOT_LENGTH = ARM_WIDTH * 0.6

arm = s3d.box("Arm", ARM_WIDTH, ARM_LENGTH, ARM_THICKNESS)
s3d.chamfer(arm, CHAMFER_SIZE, edges="all", angle=45)
s3d.hole(arm, HOLE_DIAMETER, on=(0, -ARM_LENGTH / 2 + HOLE_OFFSET))
slot_tool = s3d.box("slot tool", SLOT_LENGTH, SLOT_WIDTH, ARM_THICKNESS / 2 + CHAMFER_SIZE + 1.0)
slot_tool = s3d.at(slot_tool, z=ARM_THICKNESS / 4 - (CHAMFER_SIZE + 1.0) / 2)
s3d.cut(arm, slot_tool)
rib_tool = s3d.box("rib tool", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH + CHAMFER_SIZE + 1.0)
rib_tool = s3d.at(rib_tool, z=ARM_THICKNESS - RIB_DEPTH / 2 - (RIB_DEPTH + CHAMFER_SIZE + 1.0) / 2)
rib_tools = s3d.at(rib_tool, on=s3d.grid(1, 10, 0, RIB_SPACING))
s3d.cut(arm, rib_tools)