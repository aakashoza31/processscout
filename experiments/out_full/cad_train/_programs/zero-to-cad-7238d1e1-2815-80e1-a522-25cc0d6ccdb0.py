import sand3d as s3d

OUTER_D = 80
THICKNESS = 8
CENTER_HOLE_D = 30
SMALL_HOLE_D = 4
HOLE_SPACING = 40
CSK_D = 8
CSK_ANGLE = 90

plate = s3d.cylinder("washer", OUTER_D, THICKNESS)
s3d.hole(plate, CENTER_HOLE_D)
s3d.hole(plate, SMALL_HOLE_D, on=s3d.grid(2, 1, HOLE_SPACING), csk=(CSK_D, CSK_ANGLE))