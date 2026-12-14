import sand3d as s3d

PLATE_LENGTH = 217.049
PLATE_HEIGHT = 51.69
PLATE_THICKNESS = 6.0
HOLE_RADIUS = 2.0
SIDE_HOLE_DEPTH = 10.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(3, 1, 54.5, on=s3d.Frame((0, -PLATE_HEIGHT / 2, PLATE_THICKNESS / 2), normal=(0, -1, 0))))
s3d.hole(plate, HOLE_RADIUS * 2, depth=SIDE_HOLE_DEPTH, on=[s3d.Frame((-PLATE_LENGTH / 2, 0, PLATE_THICKNESS / 2), normal=(-1, 0, 0)), s3d.Frame((PLATE_LENGTH / 2, 0, PLATE_THICKNESS / 2), normal=(1, 0, 0))])