import sand3d as s3d

OUTER_HALF = 61.8
CORNER_RADIUS = 2.0
PLATE_THICKNESS = 10.0
GRID_PITCH = 13.5
HOLE_RADIUS = 5.125
NOTCH_HALF_WIDTH = 1.0
NOTCH_HALF_HEIGHT = 1.1
NOTCH_DEPTH = 10.0

plate = s3d.extrude("plate", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(9, 5, GRID_PITCH, GRID_PITCH).move(y=2 * GRID_PITCH))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(9, 3, GRID_PITCH, GRID_PITCH).move(y=-3 * GRID_PITCH))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(6, 1, GRID_PITCH).move(x=-1.5 * GRID_PITCH, y=-GRID_PITCH))
notch = s3d.box("notch", 2 * NOTCH_HALF_WIDTH, 2 * NOTCH_HALF_HEIGHT, NOTCH_DEPTH + 2.0)
notches = s3d.at(notch, on=[s3d.Frame((-34.3, 61.8, 5.0)), s3d.Frame((34.3, 61.8, 5.0)), s3d.Frame((61.8, 34.3, 5.0)), s3d.Frame((61.8, -34.3, 5.0)), s3d.Frame((34.3, -61.8, 5.0)), s3d.Frame((-34.3, -61.8, 5.0)), s3d.Frame((-61.8, -34.3, 5.0)), s3d.Frame((-61.8, 34.3, 5.0))])
s3d.cut(plate, notches)