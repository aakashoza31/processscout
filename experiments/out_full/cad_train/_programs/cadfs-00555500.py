import sand3d as s3d

X_LEFT = -38.6
X_RIGHT = 36.95
Y_BOTTOM = 14.44
Y_TOP = 30.54
PLATE_LENGTH = 313
SIDE_HOLE_RADIUS = 5.336
END_HOLE_RADIUS = 5.363
SIDE_HOLE_Y = 22.49
PLATE_WIDTH = X_RIGHT - X_LEFT
PLATE_HEIGHT = Y_TOP - Y_BOTTOM
PLATE_CENTER_X = (X_LEFT + X_RIGHT) / 2
PLATE_CENTER_Y = (Y_BOTTOM + Y_TOP) / 2
SIDE_HOLE_D = 2 * SIDE_HOLE_RADIUS
END_HOLE_D = 2 * END_HOLE_RADIUS
SIDE_HOLE_PITCH = 70
SIDE_HOLE_FIRST_Z = 18.192
END_HOLE_Z = [10.05, 309.68]  # The two source end-hole heights, measured from the base.

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_LENGTH)

def side_hole(z):
    s3d.hole(plate, SIDE_HOLE_D, on=s3d.Frame((0, SIDE_HOLE_Y - PLATE_CENTER_Y, z), normal=(1, 0, 0)), depth=PLATE_WIDTH)

side_hole(SIDE_HOLE_FIRST_Z)
side_hole(SIDE_HOLE_FIRST_Z + SIDE_HOLE_PITCH)
side_hole(SIDE_HOLE_FIRST_Z + 2 * SIDE_HOLE_PITCH)
side_hole(SIDE_HOLE_FIRST_Z + 3 * SIDE_HOLE_PITCH)
side_hole(SIDE_HOLE_FIRST_Z + 4 * SIDE_HOLE_PITCH)
s3d.hole(plate, END_HOLE_D, on=s3d.Frame((0.826, 0, END_HOLE_Z[0]), normal=(0, 1, 0)), depth=PLATE_HEIGHT)
s3d.hole(plate, END_HOLE_D, on=s3d.Frame((0.826, 0, END_HOLE_Z[1]), normal=(0, 1, 0)), depth=PLATE_HEIGHT)