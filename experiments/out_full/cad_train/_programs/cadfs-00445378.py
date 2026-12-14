import sand3d as s3d

BASE_LENGTH = 38.0
BASE_WIDTH = 16.5
BASE_HEIGHT = 8.0
PAD_RADIUS = 1.0
PAD_HEIGHT = 1.5
PAD_X_START = -17.0
PAD_X_END = -1.5
PAD_Y_OFFSET = 5.95
PAD_COUNT_X = 2
PAD_COUNT_Y = 2

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
boss = s3d.cylinder("Boss", 2 * PAD_RADIUS, PAD_HEIGHT)
bosses = s3d.at(boss, on=s3d.grid(PAD_COUNT_X, PAD_COUNT_Y, PAD_X_END - PAD_X_START, 2 * PAD_Y_OFFSET).move(x=(PAD_X_START + PAD_X_END) / 2), z=BASE_HEIGHT)
s3d.join(base, bosses)