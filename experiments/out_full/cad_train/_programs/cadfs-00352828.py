import sand3d as s3d

X_LEFT = -33.5
X_RIGHT = 33.5
Y_BOTTOM = -7.9
Y_TOP = 7.1
BASE_HEIGHT = 6.0
PAD_WIDTH = 8.0
PAD_HEIGHT = 4.0
HOLE_RADIUS = 1.25
HOLE_DEPTH = 7.0

x_center = (X_LEFT + X_RIGHT) / 2
y_center = (Y_BOTTOM + Y_TOP) / 2
base_length = X_RIGHT - X_LEFT
base_width = Y_TOP - Y_BOTTOM
pad_offset = PAD_WIDTH / 2

part = s3d.box("Part", base_length, base_width, BASE_HEIGHT)
pads = s3d.at(s3d.box("Pad", PAD_WIDTH, base_width, PAD_HEIGHT), on=s3d.grid(2, 1, X_RIGHT - X_LEFT - PAD_WIDTH))
pads = s3d.at(pads, z=BASE_HEIGHT)
part = s3d.join(part, pads)
s3d.hole(part, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=[(-30.5, 0, BASE_HEIGHT + PAD_HEIGHT), (30.5, 0, BASE_HEIGHT + PAD_HEIGHT)])
