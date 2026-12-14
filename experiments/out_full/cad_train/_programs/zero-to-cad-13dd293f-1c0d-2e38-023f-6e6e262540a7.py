import sand3d as s3d

OUTER_DIAMETER = 100.0
COVER_THICKNESS = 8.0
INNER_RADIUS = 45.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
BOSS_DIAMETER = 40.0
BOSS_HEIGHT = 10.0
VENT_HOLE_DIAMETER = 6.0
VENT_HOLE_COUNT = 8
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 30.0
CHAMFER_WIDTH = 0.5

plate = s3d.cylinder("plate", OUTER_DIAMETER, COVER_THICKNESS)
slot_center_distance = OUTER_DIAMETER / 2 - SLOT_LENGTH / 2 - 5.0
slots = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), COVER_THICKNESS, both=True)
s3d.cut(plate, s3d.at(slots, y=slot_center_distance, z=COVER_THICKNESS / 2), s3d.at(s3d.copy(slots), y=-slot_center_distance, z=COVER_THICKNESS / 2))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=COVER_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, VENT_HOLE_DIAMETER, depth=BOSS_HEIGHT + COVER_THICKNESS, on=s3d.ring(VENT_HOLE_COUNT, BOSS_DIAMETER / 2 - 12.0).move(z=COVER_THICKNESS + BOSS_HEIGHT))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
s3d.chamfer(plate, CHAMFER_WIDTH, edges="cut", angle=89)
