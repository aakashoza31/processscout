import sand3d as s3d

PLATE_LENGTH = 46.0
PLATE_WIDTH = 32.0
PLATE_THICKNESS = 2.5
CORNER_RADIUS = 1.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 0.5
BOSS_X_OFFSET = 15.0
BOSS_Y_OFFSET = 8.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
bosses = s3d.at(boss, on=s3d.grid(2, 2, 2 * BOSS_X_OFFSET, 2 * BOSS_Y_OFFSET), z=PLATE_THICKNESS)
s3d.join(plate, bosses)
