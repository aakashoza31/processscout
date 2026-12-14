import sand3d as s3d

X_START = -30
X_STEP_1 = -23
X_STEP_2 = 0
X_END = 4
WIDTH = 13.09
DEPTH_LEFT = 15
DEPTH_MIDDLE = 2
DEPTH_RIGHT = 5.5

part = s3d.extrude("Stepped extrusion", s3d.poly([(X_START, 0), (X_END, 0), (X_END, DEPTH_RIGHT), (X_STEP_2, DEPTH_RIGHT), (X_STEP_2, DEPTH_MIDDLE), (X_STEP_1, DEPTH_MIDDLE), (X_STEP_1, DEPTH_LEFT), (X_START, DEPTH_LEFT)]), WIDTH, on=s3d.Frame((0, WIDTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))