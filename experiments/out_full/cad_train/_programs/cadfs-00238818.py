import sand3d as s3d
LEFT = -44.19
RIGHT = 42.53
TOP = 45.43
BOTTOM = -44.6
NOTCH_TOP = 11.63
NOTCH_BOTTOM = -9.72
NOTCH_END = -20.32
DEPTH = 25.4
PROFILE = [(LEFT, TOP), (RIGHT, TOP), (RIGHT, BOTTOM), (LEFT, BOTTOM), (LEFT, NOTCH_BOTTOM), (NOTCH_END, NOTCH_BOTTOM), (NOTCH_END, NOTCH_TOP), (LEFT, NOTCH_TOP)]
part = s3d.extrude("ExtrudedNotchedProfile", s3d.poly(PROFILE), DEPTH, on=s3d.Frame((-DEPTH / 2, 0.83, -BOTTOM), normal=(1, 0, 0), up=(0, 0, 1)))