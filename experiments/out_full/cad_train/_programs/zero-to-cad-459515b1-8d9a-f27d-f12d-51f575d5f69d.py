import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 50
BLOCK_HEIGHT = 20
BEARING_DIAMETER = 30
BEARING_HEIGHT = 15
PIN_CLEARANCE = 0.5
SLOT_WIDTH = 8
SLOT_LENGTH = BLOCK_LENGTH * 0.6
RIB_THICKNESS = 4
RIB_HEIGHT = 5
RIB_CLEARANCE = 2
HOLE_DIAMETER = 5
HOLE_OFFSET = 10
POCKET_WIDTH = 12
POCKET_LENGTH = 20
POCKET_DEPTH = 5

bearing_radius = BEARING_DIAMETER / 2 + PIN_CLEARANCE
rib_position = BLOCK_LENGTH / 2 - RIB_THICKNESS / 2
rib_width = BLOCK_WIDTH - 2 * RIB_CLEARANCE
cutter_clearance = BLOCK_HEIGHT * 0.01
base = s3d.box("Result", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_width, RIB_HEIGHT), z=0)
ribs = s3d.at(ribs, x=0, on=s3d.grid(2, 1, 2 * rib_position))
s3d.join(base, ribs)
s3d.hole(base, bearing_radius * 2, depth=BEARING_HEIGHT, on=(0, 0, BLOCK_HEIGHT))
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, BLOCK_HEIGHT + cutter_clearance), z=-cutter_clearance / 2)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH), y=BLOCK_WIDTH / 4, z=BLOCK_HEIGHT - POCKET_DEPTH)
s3d.cut(base, pocket)