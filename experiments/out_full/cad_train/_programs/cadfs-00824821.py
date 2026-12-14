import sand3d as s3d

LENGTH = 198.4375
WIDTH = 69.85
HEIGHT = 12.7
WALL = 2.54
BOTTOM = 2.54
BOSS_OUTER_RADIUS = 6.51
BOSS_INNER_RADIUS = 3.97
BOSS_HEIGHT = 7.9375
BOSS_X = LENGTH - 20.0
BOSS_Y = WIDTH - 9.525

tray = s3d.extrude("ParametricTray", s3d.rect(LENGTH, WIDTH), BOTTOM)
walls = s3d.extrude("walls", s3d.rect(LENGTH, WIDTH), HEIGHT - BOTTOM)
s3d.pocket(walls, s3d.rect(LENGTH - 2 * WALL, WIDTH - 2 * WALL), depth=HEIGHT - BOTTOM)
walls = s3d.at(walls, z=BOTTOM)
s3d.join(tray, walls)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_OUTER_RADIUS, BOSS_HEIGHT), x=BOSS_X - LENGTH / 2, y=BOSS_Y - WIDTH / 2, z=BOTTOM)
s3d.join(tray, boss)
s3d.hole(tray, 2 * BOSS_INNER_RADIUS, on=(BOSS_X - LENGTH / 2, BOSS_Y - WIDTH / 2))