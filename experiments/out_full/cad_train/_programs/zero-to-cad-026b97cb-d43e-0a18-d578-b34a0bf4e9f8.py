import sand3d as s3d

TOTAL_LENGTH = 80.0
BOSS_LENGTH = 20.0
SHAFT_LENGTH = TOTAL_LENGTH - BOSS_LENGTH
BASE_RADIUS = 12.0
BOSS_RADIUS = 15.0
TIP_RADIUS = 5.0
FILLET_RADIUS = 1.5
HOLE_DIAMETER = 4.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 6.0

body = s3d.loft("body",
    s3d.at(s3d.circle(2 * BASE_RADIUS), z=0),
    s3d.at(s3d.circle(2 * BOSS_RADIUS), z=BOSS_LENGTH),
    s3d.at(s3d.circle(2 * TIP_RADIUS), z=TOTAL_LENGTH),
    follow=True)
s3d.hole(body, HOLE_DIAMETER, depth=TOTAL_LENGTH)
slot = s3d.box("slot", SLOT_WIDTH, SLOT_DEPTH, TOTAL_LENGTH)
s3d.cut(body, slot)
