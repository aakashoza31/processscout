import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 0.0
DISC_THICKNESS = 8.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 4.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_COUNT = 6
SLOT_DEPTH = 4.0
SENSOR_HOLE_RADIUS = 3.0
SENSOR_HOLE_DEPTH = 6.0
SENSOR_OFFSET_RADIUS = 20.0
CHAMFER_DISTANCE = 0.8
CUTTER_EXTRA_DEPTH = DISC_THICKNESS + BOSS_HEIGHT
CUTTER_EXTRA_RADIUS = OUTER_RADIUS + SLOT_LENGTH

plate = s3d.cylinder("disc", OUTER_RADIUS * 2, DISC_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=DISC_THICKNESS)
s3d.join(plate, boss)
slot_profile = s3d.rect(SLOT_LENGTH, SLOT_WIDTH)
slot_tool = s3d.extrude("slot cutter", slot_profile, SLOT_DEPTH)
slots = s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, OUTER_RADIUS - SLOT_LENGTH / 2))
s3d.cut(plate, slots)
s3d.hole(plate, SENSOR_HOLE_RADIUS * 2, on=(SENSOR_OFFSET_RADIUS, 0), depth=SENSOR_HOLE_DEPTH)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all", angle=28.65)