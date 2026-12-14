import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 30.0
CHANNEL_HEIGHT = 20.0
WALL_THICKNESS = 3.0
INNER_FILLET_RADIUS = 2.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
NUM_HOLES = 3

outer = s3d.extrude("Channel", s3d.rect(CHANNEL_LENGTH, CHANNEL_WIDTH, r=INNER_FILLET_RADIUS), CHANNEL_HEIGHT)
cavity_height = CHANNEL_HEIGHT - WALL_THICKNESS
cavity_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
cavity_length = CHANNEL_LENGTH - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.extrude("Interior cavity", s3d.rect(cavity_length, cavity_width, r=INNER_FILLET_RADIUS), cavity_height + WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(outer, cavity)
slot_depth = 2 * WALL_THICKNESS
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, slot_depth, SLOT_HEIGHT), y=CHANNEL_WIDTH / 2 - slot_depth / 2, z=-SLOT_HEIGHT / 2)
s3d.cut(outer, slot)
hole_frames = s3d.grid(NUM_HOLES, 1, HOLE_SPACING, on=s3d.Frame((0, -CHANNEL_WIDTH / 2, WALL_THICKNESS / 2), normal=(0, -1, 0)))
s3d.hole(outer, HOLE_DIAMETER, on=hole_frames)