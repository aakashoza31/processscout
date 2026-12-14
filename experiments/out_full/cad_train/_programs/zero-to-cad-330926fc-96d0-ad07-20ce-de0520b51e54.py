import sand3d as s3d

HEX_RADIUS = 30
CIRCLE_RADIUS = 15
LOFT_HEIGHT = 40
VENT_WIDTH = 10
VENT_HEIGHT = 5
FILLET_RADIUS = 1
CHAMFER_DISTANCE = 1
BOSS_RADIUS = 6
BOSS_HEIGHT = 5

body = s3d.loft("LoftBody", s3d.at(s3d.polygon(6, HEX_RADIUS * 2), z=0), s3d.at(s3d.circle(CIRCLE_RADIUS * 2), z=LOFT_HEIGHT))
vent = s3d.at(s3d.box("vent", VENT_WIDTH, VENT_HEIGHT, LOFT_HEIGHT + 2), z=-1)
body = s3d.cut(body, vent)
boss_straight_height = BOSS_HEIGHT - CHAMFER_DISTANCE
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, boss_straight_height), z=LOFT_HEIGHT)
bevel = s3d.at(s3d.cone("boss_chamfer", BOSS_RADIUS * 2, CHAMFER_DISTANCE, d2=(BOSS_RADIUS - CHAMFER_DISTANCE) * 2), z=LOFT_HEIGHT + boss_straight_height)
body = s3d.join(body, boss, bevel)