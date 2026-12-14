import sand3d as s3d

JAW_LENGTH = 70
JAW_WIDTH = 30
JAW_THICKNESS = 8
WALL_THICKNESS = 5
GUSSET_HEIGHT = 20
GUSSET_THICKNESS = 6
PILOT_HOLE_DIA = 5
PILOT_OFFSET = 15
EDGE_CHAMFER = 1.0
SLOT_WIDTH = 6
SLOT_LENGTH = 12

jaw = s3d.at(s3d.box("Jaw", JAW_WIDTH, JAW_LENGTH, JAW_THICKNESS), y=-GUSSET_HEIGHT / 2)
gusset = s3d.at(s3d.box("Gusset", GUSSET_THICKNESS, GUSSET_HEIGHT, JAW_THICKNESS), y=JAW_LENGTH / 2)
s3d.join(jaw, gusset)
slot_tool = s3d.at(s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), JAW_THICKNESS), y=-GUSSET_HEIGHT / 2)
s3d.cut(jaw, slot_tool)
s3d.chamfer(jaw, EDGE_CHAMFER)