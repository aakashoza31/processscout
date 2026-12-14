import sand3d as s3d

WIDTH = 190.5
THICKNESS = 38.1
CORNER_RADIUS = 3.175
LENGTH = 1828.8
NOTCH_START_X = 38.1
NOTCH_END_X = WIDTH / 2
NOTCH_LENGTH = 57.15

bar = s3d.extrude("RoundedBar", s3d.rect(WIDTH, THICKNESS, r=CORNER_RADIUS), LENGTH)
bar = s3d.at(bar, rx=-90, z=THICKNESS / 2)
notch = s3d.box("Notch", NOTCH_END_X - NOTCH_START_X, NOTCH_LENGTH, THICKNESS + 2)
notch = s3d.at(notch, x=(NOTCH_START_X + NOTCH_END_X) / 2, y=NOTCH_LENGTH / 2, z=-1)
s3d.cut(bar, notch)