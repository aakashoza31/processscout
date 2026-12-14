import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 10.0
CENTRAL_HOLE_DIA = 15.0
TAP_HOLE_DIA = 6.0
TAP_HOLE_OFFSET_RADIUS = 30.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
CHAMFER_DISTANCE = 1.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0
COUNTERSINK_DIA = 10.0
COUNTERSINK_DEPTH = 2.0

plate = s3d.cylinder("plate", OUTER_DIAMETER, THICKNESS)
plate = s3d.hole(plate, CENTRAL_HOLE_DIA)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=0)
plate = s3d.join(plate, boss)
s3d.hole(plate, TAP_HOLE_DIA, on=s3d.ring(2, TAP_HOLE_OFFSET_RADIUS), csk=(COUNTERSINK_DIA, 90))
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + COUNTERSINK_DEPTH + 2.0), x=OUTER_DIAMETER / 2 - SLOT_WIDTH / 2, z=-2.0)
s3d.cut(plate, slot)