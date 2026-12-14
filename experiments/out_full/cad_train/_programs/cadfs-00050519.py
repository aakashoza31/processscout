import sand3d as s3d

SIDE = 55.88
THICKNESS = 11.9888
HOLE_RADIUS = 6.35
HOLE_X = -15.24

plate = s3d.box("Plate", SIDE, SIDE, THICKNESS)
s3d.transform(plate, z=-THICKNESS / 2)
s3d.hole(plate, HOLE_RADIUS * 2, on=(HOLE_X, 0))