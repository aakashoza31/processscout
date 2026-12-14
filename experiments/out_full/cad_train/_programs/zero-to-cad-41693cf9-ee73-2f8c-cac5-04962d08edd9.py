import sand3d as s3d

WIDTH = 80
DEPTH = 50
THICKNESS = 5
HOLE_D = 5
HOLE_X_PITCH = 11
HOLE_Y_PITCH = 22
NOTCH_WIDTH = 20
NOTCH_DEPTH = 6

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH), THICKNESS)
notch = s3d.extrude("notch", s3d.rect(NOTCH_DEPTH, NOTCH_WIDTH), THICKNESS)
notch = s3d.at(notch, x=WIDTH / 2 - NOTCH_DEPTH / 2)
s3d.cut(plate, notch)
s3d.hole(plate, HOLE_D, on=s3d.grid(5, 2, HOLE_X_PITCH, HOLE_Y_PITCH))