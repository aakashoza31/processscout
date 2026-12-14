import sand3d as s3d

PLATE_LENGTH = 90.0
PLATE_WIDTH = 70.0
PLATE_THICKNESS = 6.0
SLOT_LENGTH = 80.0
SLOT_WIDTH = 8.0
HOLE_DIAMETER = 6.0
HOLE_CIRCLE_RADIUS = 30.0
CHAMFER_SIZE = 1.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 3.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.hole(plate, SLOT_WIDTH, on=(0, 0))
# Replace the round opening with the long round-ended slot profile.
plate = s3d.cut(plate, s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + BOSS_HEIGHT * 2, both=True))
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(12, HOLE_CIRCLE_RADIUS))