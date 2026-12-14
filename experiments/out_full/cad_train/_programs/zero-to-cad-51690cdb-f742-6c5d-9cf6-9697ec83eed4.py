import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_OFFSET = 12.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
POCKET_OUTER_DIAMETER = 45.0
POCKET_INNER_DIAMETER = 35.0
POCKET_DEPTH = 4.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
slot_y = PLATE_WIDTH / 2 - SLOT_OFFSET
slots = s3d.extrude("Slots", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS + BOSS_HEIGHT + POCKET_DEPTH)
slots = s3d.at(slots, y=slot_y, z=-POCKET_DEPTH)
slots_other = s3d.transform(s3d.copy(slots), mirror="y")
s3d.cut(plate, slots, slots_other)

boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)

mount_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
mount_y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, depth=PLATE_THICKNESS + PLATE_THICKNESS + BOSS_HEIGHT + POCKET_DEPTH, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y).move(x=-mount_x, y=-mount_y))