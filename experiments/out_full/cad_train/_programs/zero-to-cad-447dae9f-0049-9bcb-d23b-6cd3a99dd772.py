import sand3d as s3d

OUTER_DIAMETER = 80.0
TOTAL_HEIGHT = 40.0
STEP1_DIAMETER = 60.0
STEP1_HEIGHT = 15.0
STEP2_DIAMETER = 40.0
COUNTERBORE_THROUGH_DIA = 10.0
COUNTERBORE_DIAMETER = 20.0
COUNTERBORE_DEPTH = 5.0
MOUNT_HOLE_DIAMETER = 5.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 12.0
BOSS_HOLE_OFFSET = 4.0

body = s3d.cylinder("Socket", OUTER_DIAMETER, TOTAL_HEIGHT)
s3d.hole(body, STEP1_DIAMETER, depth=STEP1_HEIGHT, on=body.face("bottom"))
s3d.hole(body, STEP2_DIAMETER, depth=TOTAL_HEIGHT - STEP1_HEIGHT, on=body.face("top"))

boss = s3d.cylinder("Mounting boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.hole(boss, MOUNT_HOLE_DIAMETER, on=[(0, -BOSS_HEIGHT / 2 + BOSS_HOLE_OFFSET), (0, BOSS_HEIGHT / 2 - BOSS_HOLE_OFFSET)])
boss_center_x = OUTER_DIAMETER / 2 - BOSS_RADIUS / 2
boss = s3d.at(boss, x=boss_center_x, z=BOSS_HEIGHT / 2)
s3d.join(body, boss)