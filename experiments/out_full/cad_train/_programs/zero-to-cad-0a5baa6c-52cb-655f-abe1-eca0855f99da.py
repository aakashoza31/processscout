import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 6.0
CHAMFER_SIZE = 2.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
PIN_HOLE_DIAMETER = 6.0
SLOT_WIDTH = 2.0
NUM_SLOTS = 5
SLOT_CLEARANCE = 2.0

SLOT_SPACING = LENGTH / (NUM_SLOTS + 1)
BOSS_OVERLAP = THICKNESS / 1000
plate = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH), THICKNESS - CHAMFER_SIZE)
bevel = s3d.at(s3d.extrude("bevel", s3d.rect(LENGTH, WIDTH), CHAMFER_SIZE, taper=45), z=THICKNESS - CHAMFER_SIZE)
s3d.join(plate, bevel)
slots = s3d.rect(SLOT_WIDTH, WIDTH - 2 * SLOT_CLEARANCE)
s3d.cut(plate, s3d.at(s3d.extrude("slot", slots, THICKNESS + 2 * SLOT_CLEARANCE), on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING)))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT + BOSS_OVERLAP), z=THICKNESS - BOSS_OVERLAP)
s3d.join(plate, boss)
s3d.hole(plate, PIN_HOLE_DIAMETER, depth=THICKNESS + BOSS_HEIGHT + 2 * SLOT_CLEARANCE)
