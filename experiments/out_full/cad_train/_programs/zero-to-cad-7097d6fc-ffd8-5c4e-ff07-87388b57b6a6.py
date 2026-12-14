import sand3d as s3d

WIDTH = 80
HEIGHT = 40
DEPTH = 10
WALL_THICKNESS = 8
BOSS_DIAMETER = 20
BOSS_HEIGHT = 30
SLOT_WIDTH = 6
SLOT_LENGTH = 30
SLOT_SPACING = 15
NUM_SLOTS = 3
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 30
CHAMFER_SIZE = 1

plate = s3d.extrude("base plate", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER_SIZE), DEPTH)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=DEPTH)
s3d.join(plate, boss)
slots = s3d.at(s3d.extrude("clearance slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), DEPTH + BOSS_HEIGHT), on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING))
s3d.cut(plate, slots)
holes = s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, WIDTH - 2 * MOUNT_HOLE_OFFSET, HEIGHT - 2 * MOUNT_HOLE_OFFSET), depth=DEPTH)