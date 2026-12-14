import sand3d as s3d

PLATE_LENGTH = 127.0
PLATE_WIDTH = 63.5
PLATE_THICKNESS = 12.7
BOSS_RADIUS = 9.525
BOSS_X_LEFT = -40.18
BOSS_X_RIGHT = 34.11

plate = s3d.at(s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=BOSS_RADIUS)
left_boss = s3d.at(s3d.cylinder("Boss_left", 2 * BOSS_RADIUS, PLATE_WIDTH), x=BOSS_X_LEFT, y=PLATE_WIDTH / 2, z=BOSS_RADIUS, rx=90)
right_boss = s3d.at(s3d.cylinder("Boss_right", 2 * BOSS_RADIUS, PLATE_WIDTH), x=BOSS_X_RIGHT, y=PLATE_WIDTH / 2, z=BOSS_RADIUS, rx=90)
s3d.join(plate, left_boss, right_boss)