import sand3d as s3d

BODY_DIAMETER = 50.0
BODY_LENGTH = 70.0
POCKET_DIAMETER = 30.0
POCKET_LENGTH = 12.0
POCKET_POSITION = 20.0
FRONT_BEVEL_LEN = 8.0
BORE_DIAMETER = 10.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 30.0
SLOT_OFFSET = 15.0
SLOT_DEPTH = 20.0
CHAMFER_DISTANCE = 1.0

body_radius = BODY_DIAMETER / 2
pocket_radius = POCKET_DIAMETER / 2
shoulder_z = BODY_LENGTH - FRONT_BEVEL_LEN - POCKET_POSITION
body = s3d.revolve("KnobBody", [(0, 0), (body_radius, 0), (body_radius, shoulder_z), (pocket_radius, shoulder_z), (pocket_radius, shoulder_z + POCKET_LENGTH), (body_radius, shoulder_z + POCKET_LENGTH), (body_radius, BODY_LENGTH - FRONT_BEVEL_LEN), (0, BODY_LENGTH)])
s3d.hole(body, BORE_DIAMETER)
slot_tool = s3d.at(s3d.box("SlotCutter", SLOT_HEIGHT, SLOT_WIDTH, SLOT_DEPTH), x=SLOT_OFFSET, z=-SLOT_DEPTH / 2, ry=90)
s3d.cut(body, slot_tool)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all")