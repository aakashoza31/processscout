import sand3d as s3d
import math

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
FRAME_THICKNESS = 5.0
FRAME_FILLET = 2.0
FRAME_CHAMFER = 0.5
LOFT_DEPTH = 20.0
BACK_SCALE_FACTOR = 0.85
SLOT_ANGLE = 30.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 12.0
NUM_SLOT_ROWS = 4

INNER_WIDTH = OUTER_WIDTH - 2 * FRAME_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - 2 * FRAME_THICKNESS
SLOT_SPACING = INNER_WIDTH / (NUM_SLOT_ROWS + 1)

plate = s3d.box("frame", OUTER_WIDTH, OUTER_HEIGHT, FRAME_THICKNESS)
s3d.fillet(plate, FRAME_FILLET, edges="all")
body = s3d.loft("loft_body",
    s3d.at(s3d.rect(INNER_WIDTH, INNER_HEIGHT), z=0),
    s3d.at(s3d.rect(INNER_WIDTH * BACK_SCALE_FACTOR, INNER_HEIGHT * BACK_SCALE_FACTOR), z=LOFT_DEPTH))
s3d.join(plate, body)
slot_tool = s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, LOFT_DEPTH + 0.2)
slot_frames = s3d.grid(NUM_SLOT_ROWS, 1, SLOT_SPACING, on=s3d.Frame().turn(rz=SLOT_ANGLE))
slots = s3d.at(slot_tool, on=slot_frames, z=-0.1)
s3d.cut(plate, slots)