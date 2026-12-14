import sand3d as s3d

PLATE_WIDTH = 19.0
PLATE_LENGTH = 25.0
PLATE_THICKNESS = 2.0
BOSS_WIDTH = 2 * 3.63
BOSS_LENGTH = 6.55
BOSS_HEIGHT = 8.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH), PLATE_THICKNESS)
boss = s3d.extrude("boss", s3d.rect(BOSS_WIDTH, BOSS_LENGTH), BOSS_HEIGHT)
boss = s3d.at(boss, y=-(PLATE_LENGTH - BOSS_LENGTH) / 2, z=PLATE_THICKNESS)
s3d.join(plate, boss)