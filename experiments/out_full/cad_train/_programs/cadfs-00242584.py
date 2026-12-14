import sand3d as s3d

BAR_WIDTH = 40.0
BAR_DEPTH = 40.0
BAR_LENGTH = 500.0
NOTCH_WIDTH = 15.0
NOTCH_HEIGHT = 6.0
NOTCH_DEPTH = 25.0

bar = s3d.box("ParametricBar", BAR_WIDTH, BAR_DEPTH, BAR_LENGTH)
notches = s3d.box("NotchCutter", NOTCH_DEPTH, NOTCH_WIDTH, NOTCH_HEIGHT)
notch_frames = [s3d.Frame((0, -BAR_DEPTH / 2 + NOTCH_WIDTH / 2, 43.9 + NOTCH_HEIGHT / 2)), s3d.Frame((0, -BAR_DEPTH / 2 + NOTCH_WIDTH / 2, 263.9 + NOTCH_HEIGHT / 2)), s3d.Frame((0, -BAR_DEPTH / 2 + NOTCH_WIDTH / 2, 483.9 + NOTCH_HEIGHT / 2))]
notches = s3d.at(notches, on=notch_frames, x=-BAR_WIDTH / 2 + NOTCH_DEPTH / 2)
s3d.cut(bar, notches)