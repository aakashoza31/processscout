import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 3.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 8.0
RIB_MARGIN = 5.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 12.0
SLOT_SPACING_X = 15.0
SLOT_SPACING_Y = 20.0
SLOT_MARGIN = 5.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("base_plate", s3d.rect(COVER_WIDTH, COVER_LENGTH, chamfer=CHAMFER_SIZE), COVER_THICKNESS)
slot_tool = s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, chamfer=CHAMFER_SIZE), COVER_THICKNESS + 0.2)
slot_frames = s3d.grid(2, 1, SLOT_WIDTH + SLOT_SPACING_X).move(x=-9.5, y=-29)
slot_frames += s3d.grid(2, 1, SLOT_WIDTH + SLOT_SPACING_X).move(x=-2, y=3)
slots = s3d.at(slot_tool, on=slot_frames, z=-0.1)
s3d.cut(plate, slots)