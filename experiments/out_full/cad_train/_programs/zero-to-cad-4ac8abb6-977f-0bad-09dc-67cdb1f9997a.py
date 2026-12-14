import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 90.0
PLATE_THICKNESS = 6.0
CORNER_FILLET_RADIUS = 8.0
CHAMFER_SIZE = 0.5
HOLE_RADIUS = 4.5
HOLE_DEPTH = 5.0
ARRAY_RADIUS = 30.0
SLOT_LENGTH = 25.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 20.0
NUM_SLOTS = 3
BOSS_WIDTH = 30.0
BOSS_LENGTH = 40.0
BOSS_HEIGHT = 2.0
HOLE_COUNT = 12

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, r=CORNER_FILLET_RADIUS), PLATE_THICKNESS)
boss = s3d.extrude("boss", s3d.rect(BOSS_WIDTH, BOSS_LENGTH), BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top")
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)
slot_tool = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + BOSS_HEIGHT + 2 * CHAMFER_SIZE)
slots = s3d.at(slot_tool, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING), z=-CHAMFER_SIZE)
s3d.cut(plate, slots)
s3d.hole(plate, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.ring(HOLE_COUNT, ARRAY_RADIUS).move(z=PLATE_THICKNESS + BOSS_HEIGHT))