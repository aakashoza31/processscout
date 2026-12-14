import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 15.0
CENTRAL_HOLE_DIA = 12.0
SLOT_WIDTH = 8.0
SLOT_LENGTH_FACTOR = 0.6
SLOT_LENGTH = (OUTER_DIAMETER - INNER_DIAMETER) * SLOT_LENGTH_FACTOR / 2.0
CHAMFER_SIZE = 1.0
NUM_SLOTS = 12
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 4.0

ring = s3d.revolve("Ring", [(INNER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, THICKNESS - CHAMFER_SIZE), (OUTER_DIAMETER / 2 - CHAMFER_SIZE, THICKNESS), (INNER_DIAMETER / 2 + CHAMFER_SIZE, THICKNESS), (INNER_DIAMETER / 2, THICKNESS - CHAMFER_SIZE)])
notch = s3d.at(s3d.box("RimNotch", NOTCH_WIDTH, NOTCH_DEPTH, THICKNESS + 2), z=-1)
notch_frames = s3d.ring(4, OUTER_DIAMETER / 2 - NOTCH_DEPTH / 2).turn(rz=0)
s3d.cut(ring, s3d.at(notch, on=notch_frames))
slot_center_radius = INNER_DIAMETER / 2 + SLOT_LENGTH
slot = s3d.at(s3d.box("RadialSlot", SLOT_LENGTH, SLOT_WIDTH, THICKNESS + 2), z=-1)
slot_frames = s3d.ring(NUM_SLOTS, slot_center_radius)
s3d.cut(ring, s3d.at(slot, on=slot_frames))