import sand3d as s3d

X_LEFT = -64.96
X_RIGHT = 62.04
Z_TOP = 27.21
Z_BOTTOM = -36.29
DEPTH = 38.1
CUT_Y_START = -38.47
CUT_Z_END = 26.67

WIDTH = X_RIGHT - X_LEFT
HEIGHT = Z_TOP - Z_BOTTOM
cut_z_at_front = Z_BOTTOM + ((-DEPTH - CUT_Y_START) / (0.0 - CUT_Y_START)) * (CUT_Z_END - Z_BOTTOM)
section = s3d.poly([(-DEPTH / 2, cut_z_at_front - Z_BOTTOM), (-DEPTH / 2, HEIGHT), (DEPTH / 2, HEIGHT), (DEPTH / 2, CUT_Z_END - Z_BOTTOM)])
frame = s3d.Frame((-(WIDTH / 2), -DEPTH / 2, 0), normal=(1, 0, 0), up=(0, 0, 1))
part = s3d.extrude("mesh", section, WIDTH, on=frame)