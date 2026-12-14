import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_HEIGHT = 8.0
HEX_DIAMETER = 60.0
SLOT_WIDTH = 20.0
SLOT_LENGTH = 40.0
SLOT_DEPTH = FRAME_HEIGHT + 1.0
SCREW_HOLE_DIAMETER = 3.0
EDGE_CHAMFER = 0.5
HOLE_MARGIN = 2.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=EDGE_CHAMFER), BASE_THICKNESS)
frame = s3d.at(s3d.extrude("hex frame", s3d.polygon(6, HEX_DIAMETER), FRAME_HEIGHT), z=BASE_THICKNESS)
base = s3d.join(base, frame)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH), z=BASE_THICKNESS + FRAME_HEIGHT - SLOT_DEPTH)
base = s3d.cut(base, slot)
hole_frames = s3d.grid(3, 2, SLOT_WIDTH / 2 - HOLE_MARGIN, SLOT_LENGTH - 2 * HOLE_MARGIN)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=hole_frames)
