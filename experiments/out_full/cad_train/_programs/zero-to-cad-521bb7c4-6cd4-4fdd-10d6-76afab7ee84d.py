import sand3d as s3d

PLATE_OUTER_RADIUS = 40
PLATE_THICKNESS = 10
BOSS_RADIUS = 12
BOSS_HEIGHT = 8
SLOT_WIDTH = 8
SLOT_LENGTH = 30
SLOT_OFFSET = 20
CHAMFER_DISTANCE = 1
BOSS_HOLE_DIAMETER = 6

plate = s3d.cylinder("plate", 2 * PLATE_OUTER_RADIUS, PLATE_THICKNESS)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.join(plate, boss)
slots = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS), on=[s3d.Frame((-SLOT_OFFSET, 0, 0)), s3d.Frame((SLOT_OFFSET, 0, 0))])
s3d.cut(plate, slots)
s3d.hole(plate, BOSS_HOLE_DIAMETER)