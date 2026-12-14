import sand3d as s3d

TOOTH_COUNT = 48
OUTER_RADIUS = 60.0
ROOT_RADIUS = 53.99
THICKNESS = 24.0
RECESS_DEPTH = 8.0
RECESS_RADIUS = 44.03
BOSS_RADIUS = 10.95
BORE_RADIUS = 4.0
ROOT_HALF_WIDTH = 1.52
TIP_HALF_WIDTH = 3.7
TIP_Y = 59.99
ROOT_Y = 53.99

MODULE = 2 * OUTER_RADIUS / (TOOTH_COUNT + 2)
gear = s3d.gear("Gear", TOOTH_COUNT, MODULE, THICKNESS, bore=BORE_RADIUS)
s3d.hole(gear, 2 * RECESS_RADIUS, depth=RECESS_DEPTH, on=gear.face("top"))
s3d.hole(gear, 2 * RECESS_RADIUS, depth=RECESS_DEPTH, on=gear.face("bottom"))
boss = s3d.cylinder("CentralBoss", 2 * BOSS_RADIUS, THICKNESS)
boss = s3d.hole(boss, 2 * BORE_RADIUS)
s3d.join(gear, s3d.at(boss, z=0))