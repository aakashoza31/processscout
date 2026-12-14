import sand3d as s3d
OUTER_SIZE = 70.0
HEIGHT = 30.0
WALL_THICKNESS = 3.0
PAD_WIDTH = 40.0
PAD_DEPTH = 4.0
CHAMFER = 0.8
SLOT_WIDTH = 3.0
SLOT_LENGTH = 20.0
SLOTS_PER_EDGE = 3
SLOT_MARGIN = 5.0
size = OUTER_SIZE - 2 * WALL_THICKNESS
spacing = (size - 2 * SLOT_MARGIN - SLOT_WIDTH) / (SLOTS_PER_EDGE - 1)
body = s3d.extrude("Spacer", s3d.rect(OUTER_SIZE, OUTER_SIZE, chamfer=CHAMFER), HEIGHT)
s3d.cut(body, s3d.at(s3d.box("Pad recess", PAD_WIDTH, PAD_WIDTH, PAD_DEPTH), z=HEIGHT-PAD_DEPTH))
s3d.cut(body, s3d.at(s3d.box("Inner cavity", size, size, HEIGHT-2*WALL_THICKNESS), z=WALL_THICKNESS))
slot_tool = s3d.box("Slot tool", SLOT_WIDTH, SLOT_LENGTH, HEIGHT + WALL_THICKNESS)
slot_tools = [s3d.at(s3d.copy(slot_tool), x=-25.5, y=35, z=5, rx=90), s3d.at(s3d.copy(slot_tool), x=0.5, y=35, z=5, rx=90), s3d.at(s3d.copy(slot_tool), x=26.5, y=35, z=5, rx=90), s3d.at(s3d.copy(slot_tool), x=-25.5, y=-35, z=5, rx=-90), s3d.at(s3d.copy(slot_tool), x=0.5, y=-35, z=5, rx=-90), s3d.at(s3d.copy(slot_tool), x=26.5, y=-35, z=5, rx=-90), s3d.at(s3d.copy(slot_tool), x=35, y=-25.5, z=5, rx=90, rz=90), s3d.at(s3d.copy(slot_tool), x=35, y=0.5, z=5, rx=90, rz=90), s3d.at(s3d.copy(slot_tool), x=35, y=26.5, z=5, rx=90, rz=90), s3d.at(s3d.copy(slot_tool), x=-35, y=-25.5, z=5, rx=-90, rz=90), s3d.at(s3d.copy(slot_tool), x=-35, y=0.5, z=5, rx=-90, rz=90), s3d.at(s3d.copy(slot_tool), x=-35, y=26.5, z=5, rx=-90, rz=90)]
s3d.delete(slot_tool)
s3d.cut(body, *slot_tools)
s3d.at(body, z=0)