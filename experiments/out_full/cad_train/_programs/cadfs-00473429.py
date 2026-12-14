import sand3d as s3d

PLATE_WIDTH = 2.0 * 59.42
PLATE_HEIGHT = 2.0 * 16.12
PLATE_DEPTH = 69.088
BOSS_CENTER_Z = 32.48
THROUGH_RADIUS = 15.06
BOSS_RADIUS = 26.34
BOSS_DEPTH = 28.448
CUT_DEPTH = 104.648

plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_DEPTH), y=-PLATE_HEIGHT / 2, z=BOSS_CENTER_Z, rx=90)
s3d.join(plate, boss)
s3d.hole(plate, 2 * THROUGH_RADIUS, depth=CUT_DEPTH, on=s3d.Frame((0, -PLATE_HEIGHT / 2, BOSS_CENTER_Z), normal=(0, -1, 0), up=(0, 0, 1)))