import sand3d as s3d

WIDTH = 80.0
HEIGHT = 80.0
THICKNESS = 10.0
OUTER_FRAME_MARGIN = 5.0
TAPER_HEIGHT = 6.0
TAPER_BASE = 20.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 25.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 4.0
CHAMFER = 1.0

frame = s3d.extrude("Spacer", s3d.rect(WIDTH, HEIGHT), THICKNESS)
s3d.pocket(frame, s3d.rect(WIDTH - 2 * OUTER_FRAME_MARGIN, HEIGHT - 2 * OUTER_FRAME_MARGIN), depth=THICKNESS)
slot_tool = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + 2), x=SLOT_OFFSET, y=SLOT_OFFSET, z=-1, rz=45)
slots = [slot_tool,
         s3d.at(s3d.copy(slot_tool), x=-SLOT_OFFSET, y=SLOT_OFFSET, rz=45),
         s3d.at(s3d.copy(slot_tool), x=-SLOT_OFFSET, y=-SLOT_OFFSET, rz=45),
         s3d.at(s3d.copy(slot_tool), x=SLOT_OFFSET, y=-SLOT_OFFSET, rz=45)]
s3d.cut(frame, slots)
s3d.chamfer(frame, CHAMFER)