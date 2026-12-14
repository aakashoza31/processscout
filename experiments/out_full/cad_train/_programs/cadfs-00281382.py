import sand3d as s3d

BASE_X0 = -18.17
BASE_X1 = 21.99
BASE_Y0 = -3.42
BASE_Y1 = 10.05
BASE_THICKNESS = 1.0
BAR_WIDTH = 3.5
BAR_DEPTH = 1.0
BAR_HEIGHT = 1.8
BAR_PITCH = 6.5
BAR_CENTER_X = -1.42
BAR_CENTER_Y = -5.235
LARGE_PAD_WIDTH = 5.5
LARGE_PAD_DEPTH = 5.5
LARGE_PAD_HEIGHT = 2.0
LARGE_PAD_FILLET = 1.0
HOLE_DIAMETER = 3.0
BOSS_RADIUS = 0.9
BOSS_HEIGHT = 0.5
LOWER_PAD_WIDTH = 8.0
LOWER_PAD_DEPTH = 3.0
LOWER_PAD_HEIGHT = 1.2

BASE_LENGTH = BASE_X1 - BASE_X0
BASE_WIDTH = BASE_Y1 - BASE_Y0
CENTER_X = (BASE_X0 + BASE_X1) / 2
CENTER_Y = (BASE_Y0 + BASE_Y1) / 2

part = s3d.box("plate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(BAR_WIDTH, BAR_DEPTH), BAR_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(4, 1, BAR_PITCH).move(x=BAR_CENTER_X, y=BAR_CENTER_Y), z=BASE_THICKNESS)
s3d.join(part, ribs)

pad_x = 18.44 - CENTER_X
pad_y = 6.3 - CENTER_Y
pad = s3d.box("rounded_pad", LARGE_PAD_WIDTH, LARGE_PAD_DEPTH, LARGE_PAD_HEIGHT)
s3d.fillet(pad, LARGE_PAD_FILLET)
s3d.at(pad, x=pad_x, y=pad_y, z=BASE_THICKNESS)
s3d.join(part, pad)

boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.at(boss, x=18.44 - CENTER_X, y=6.3 - CENTER_Y, z=BASE_THICKNESS + LARGE_PAD_HEIGHT)
s3d.join(part, boss)

lower_pad = s3d.box("lower_pad", LOWER_PAD_WIDTH, LOWER_PAD_DEPTH, LOWER_PAD_HEIGHT)
s3d.at(lower_pad, x=(-7.01) - CENTER_X, y=-1.3 - CENTER_Y, z=BASE_THICKNESS)
s3d.join(part, lower_pad)

s3d.hole(part, HOLE_DIAMETER, on=[(19.49 - CENTER_X, -1.12 - CENTER_Y), (-15.67 - CENTER_X, 7.75 - CENTER_Y)])