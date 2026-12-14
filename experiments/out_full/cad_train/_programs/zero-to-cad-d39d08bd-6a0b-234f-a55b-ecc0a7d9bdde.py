import sand3d as s3d

KEY_LENGTH = 80.0
KEY_WIDTH = 30.0
KEY_THICKNESS = 12.0
SLOT_WIDTH = 8.0
SLOT_MARGIN = 5.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_Y = 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 0.8

body = s3d.extrude("KeyBody", s3d.slot(KEY_LENGTH, KEY_WIDTH), KEY_THICKNESS)
s3d.cut(body, s3d.extrude("SlotCutter", s3d.rect(KEY_LENGTH - 2 * SLOT_MARGIN, SLOT_WIDTH), KEY_THICKNESS))
half_body = (KEY_LENGTH - KEY_WIDTH) / 2
hole_frames = s3d.grid(2, 2, 2 * half_body, 2 * HOLE_OFFSET_Y)
s3d.hole(body, HOLE_DIAMETER, on=hole_frames)
rib_count = int((KEY_LENGTH - 2 * SLOT_MARGIN) // RIB_SPACING)
ribs = s3d.at(s3d.extrude("GripRib", s3d.rect(RIB_WIDTH, KEY_WIDTH - 2 * CHAMFER_SIZE), RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=0)
s3d.join(body, ribs)
s3d.soften(body, FILLET_RADIUS, angle=20)