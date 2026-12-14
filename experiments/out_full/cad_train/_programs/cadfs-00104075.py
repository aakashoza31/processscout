import sand3d as s3d

BAR_WIDTH = 5.08
BAR_HEIGHT = 1.5875
BOSS_HEIGHT = 3.175
BAR_LENGTH = 76.2
BOSS_X_MIN = -24.54
BOSS_X_MAX = -19.46
BOSS_Y_MIN = 10.48
BOSS_Y_MAX = 15.56

bar_x_center = (BOSS_X_MIN + BOSS_X_MAX) / 2
bar_x_half = (BOSS_X_MAX - BOSS_X_MIN) / 2
boss_y_center = (BOSS_Y_MIN + BOSS_Y_MAX) / 2

rib = s3d.extrude("rib", [(BOSS_X_MIN, BAR_HEIGHT), (BOSS_X_MAX, 0), (BOSS_X_MAX, BAR_HEIGHT), (BOSS_X_MIN, 2 * BAR_HEIGHT)], 2 * BAR_LENGTH + BAR_WIDTH)
rib = s3d.at(rib, rx=90, y=boss_y_center - BAR_LENGTH, z=BAR_HEIGHT)
