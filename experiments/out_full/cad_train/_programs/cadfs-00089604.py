import sand3d as s3d

HALF_WIDTH = 50.8
HALF_HEIGHT = 25.4
BODY_DEPTH = 76.2
HOLE_X_OFFSET = 38.1
HOLE_Z_OFFSET = 12.7
HOLE_RADIUS = 6.35
HOLE_DEPTH = 25.4
BOSS_RADIUS = 25.4
BOSS_LENGTH = 38.1

body = s3d.at(s3d.box("Body", 2 * HALF_WIDTH, BODY_DEPTH, 2 * HALF_HEIGHT), y=19.05, z=0)
front = s3d.Frame((0, 57.15, HALF_HEIGHT), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.grid(2, 2, 2 * HOLE_X_OFFSET, 2 * HOLE_Z_OFFSET, on=front))
boss = s3d.at(s3d.cylinder("RearBoss", 2 * BOSS_RADIUS, BOSS_LENGTH), y=-19.05, rx=90, z=HALF_HEIGHT)