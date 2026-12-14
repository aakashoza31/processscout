import sand3d as s3d

BLOCK_LENGTH = 46.0
BLOCK_WIDTH = 32.0
BLOCK_HEIGHT = 24.0
MOUNT_X = 16.5
MOUNT_Y = 9.0
MOUNT_HOLE_RADIUS = 1.5
CENTER_HOLE_X = -9.0
CENTER_HOLE_RADIUS = 3.0
BOSS_RADIUS = 12.0
BOSS_LENGTH = 40.0
BOSS_Y = -2.0
BOSS_Z = 13.0

body = s3d.at(s3d.box("Body", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), x=19.5)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_LENGTH), rx=90, rz=90, x=-42.5, y=BOSS_Y, z=BOSS_Z)
s3d.join(body, boss)
s3d.hole(body, 2 * MOUNT_HOLE_RADIUS, on=s3d.grid(2, 2, 2 * MOUNT_X, 2 * MOUNT_Y).move(x=19.5))
s3d.hole(body, 2 * CENTER_HOLE_RADIUS, on=(CENTER_HOLE_X + 19.5, 0))