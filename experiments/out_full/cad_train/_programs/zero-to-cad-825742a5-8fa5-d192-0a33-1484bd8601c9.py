import sand3d as s3d

WIDTH = 40.0
DEPTH = 20.0
HEIGHT = 80.0
SLOT_WIDTH = 4.0
VERTICAL_SLOT_HEIGHT = 30.0
SLOT_DEPTH = 5.0
HORIZONTAL_SLOT_WIDTH = 10.0
HORIZONTAL_SLOT_THICKNESS = 3.0
SLOT_SPACING = 15.0
SLOT_MARGIN = 10.0
NUM_SLOTS = 3
CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0

CLEARANCE = CHAMFER + 1.0
FACE_ORIGIN_Z = HEIGHT / 2

result = s3d.box("result", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(result, CHAMFER, angle=30)
s3d.hole(result, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
vertical_slot = s3d.box("vertical_slot", SLOT_DEPTH + CLEARANCE, SLOT_WIDTH, VERTICAL_SLOT_HEIGHT)
horizontal_slot = s3d.box("horizontal_slot", SLOT_DEPTH + HORIZONTAL_SLOT_WIDTH, HORIZONTAL_SLOT_WIDTH, HORIZONTAL_SLOT_THICKNESS)
vertical_frames = s3d.grid(1, NUM_SLOTS, 0, SLOT_SPACING).move(x=WIDTH / 2 - (SLOT_DEPTH + CLEARANCE) / 2)
horizontal_frames = s3d.grid(1, NUM_SLOTS, 0, SLOT_SPACING).move(x=WIDTH / 2 - (SLOT_DEPTH + HORIZONTAL_SLOT_WIDTH) / 2)
vertical_slots = s3d.at(vertical_slot, on=vertical_frames, z=SLOT_MARGIN + VERTICAL_SLOT_HEIGHT / 2 - VERTICAL_SLOT_HEIGHT)
horizontal_slots = s3d.at(horizontal_slot, on=horizontal_frames, z=SLOT_MARGIN)
s3d.cut(result, vertical_slots, horizontal_slots)