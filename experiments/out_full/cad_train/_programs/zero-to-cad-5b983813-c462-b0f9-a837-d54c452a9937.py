import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 12.0
BASE_THICKNESS = 6.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_OFFSET = 20.0
WELD_CHAMFER = 0.5
EDGE_CHAMFER = 0.75

base = s3d.box("Part", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, edges="side")
slot_tool = s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + 2.0)
slot_tool = s3d.at(slot_tool, z=-1.0)
s3d.cut(base, s3d.at(slot_tool, on=s3d.grid(2, 1, 2 * SLOT_OFFSET)))

rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, BASE_DEPTH), RIB_HEIGHT)
s3d.chamfer(rib, WELD_CHAMFER, edges="top")
ribs = s3d.at(rib, on=s3d.grid(5, 1, RIB_SPACING), z=BASE_THICKNESS)
s3d.join(base, ribs)