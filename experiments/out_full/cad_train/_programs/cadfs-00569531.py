import sand3d as s3d

PLATE_RADIUS = 37.32
PLATE_THICKNESS = 3.0
CENTER_HOLE_RADIUS = 3.0
HOLE_A_RADIUS = 5.4
HOLE_B_RADIUS = 5.23

plate = s3d.cylinder("Plate", PLATE_RADIUS * 2, PLATE_THICKNESS + 2)
s3d.hole(plate, CENTER_HOLE_RADIUS * 2)
s3d.hole(plate, HOLE_A_RADIUS * 2, on=(-26.17, 11.35))
s3d.hole(plate, HOLE_B_RADIUS * 2, on=(-9.88, 25.51))