import sand3d as s3d

PLATE_WIDTH = 82.0
PLATE_LENGTH = 350.0
PLATE_THICKNESS = 27.5
CORNER_RADIUS = 10.0
HOLE_RADIUS = 5.0
SIDE_HOLE_DEPTH = 80.5
SIDE_HOLE_Z = PLATE_THICKNESS / 2.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-26.0, 165.0), (-26.0, 135.0), (-26.0, -135.0), (-26.0, -165.0)])
s3d.hole(plate, 2 * HOLE_RADIUS, depth=SIDE_HOLE_DEPTH, on=s3d.Frame((0, 155.0, SIDE_HOLE_Z), normal=(1, 0, 0)))