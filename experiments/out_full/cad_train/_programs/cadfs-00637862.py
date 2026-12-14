import sand3d as s3d

X_LEFT = -41.88
X_RIGHT = 34.32
Y_BOTTOM = -10.45
Y_TOP = 40.35
BASE_HEIGHT = 25.4
RAISED_HEIGHT = 25.4
RAISED_X_RIGHT = 0.0
HOLE_DIAMETER = 6.35
HORIZONTAL_HOLE_Y = 14.95
HORIZONTAL_HOLE_Z = 38.1
VERTICAL_HOLE_X = -20.94
VERTICAL_HOLE_Y = 14.95

base_width = X_RIGHT - X_LEFT
base_depth = Y_TOP - Y_BOTTOM
base_center_x = (X_LEFT + X_RIGHT) / 2
base_center_y = (Y_BOTTOM + Y_TOP) / 2
raised_width = RAISED_X_RIGHT - X_LEFT
raised_center_x = (X_LEFT + RAISED_X_RIGHT) / 2 - base_center_x
hole_y = HORIZONTAL_HOLE_Y - base_center_y

solid = s3d.box("Parametric solid", base_width, base_depth, BASE_HEIGHT)
raised = s3d.at(s3d.box("Raised", raised_width, base_depth, RAISED_HEIGHT), x=raised_center_x, z=BASE_HEIGHT)
s3d.join(solid, raised)
s3d.hole(solid, HOLE_DIAMETER, on=s3d.Frame((0, hole_y, HORIZONTAL_HOLE_Z), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(solid, HOLE_DIAMETER, on=(VERTICAL_HOLE_X - base_center_x, VERTICAL_HOLE_Y - base_center_y))