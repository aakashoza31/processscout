import sand3d as s3d

OUTER_RADIUS = 45
INNER_RADIUS = 10
PLATE_THICKNESS = 5
BOSS_RADIUS = 12
BOSS_HEIGHT = 8
HOLE_DIAMETER = 12
HOLE_RADIUS = HOLE_DIAMETER / 2
HOLE_COUNT = 6
HOLE_CIRCLE_RADIUS = 30
SLOT_LENGTH = 20
SLOT_WIDTH = 4
SLOT_COUNT = 3
CHAMFER_DISTANCE = 1

plate = s3d.extrude("plate", s3d.circle(2 * OUTER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * INNER_RADIUS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))
slot_profile = s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=CHAMFER_DISTANCE)
slots = s3d.at(s3d.extrude("slot cutter", slot_profile, PLATE_THICKNESS + BOSS_HEIGHT + 2), on=s3d.ring(SLOT_COUNT, HOLE_CIRCLE_RADIUS))
s3d.cut(plate, slots)