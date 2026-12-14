import sand3d as s3d

PLATE_WIDTH = 185
PLATE_HEIGHT = 135
CORNER_RADIUS = 5
PLATE_THICKNESS = 4
HOLE_DIAMETER = 3

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(-89, -50))
s3d.hole(plate, HOLE_DIAMETER, on=(-89, 0))
s3d.hole(plate, HOLE_DIAMETER, on=(-89, 50))
s3d.hole(plate, HOLE_DIAMETER, on=(89, -50))
s3d.hole(plate, HOLE_DIAMETER, on=(89, 0))
s3d.hole(plate, HOLE_DIAMETER, on=(89, 50))
s3d.hole(plate, HOLE_DIAMETER, on=(1.5, -47.5))
s3d.hole(plate, HOLE_DIAMETER, on=(74.5, -47.5))
s3d.hole(plate, HOLE_DIAMETER, on=(74.5, 49))
s3d.hole(plate, HOLE_DIAMETER, on=(1.5, 49))
s3d.hole(plate, HOLE_DIAMETER, on=(-74.5, -25.5))
s3d.hole(plate, HOLE_DIAMETER, on=(-59.3, 25.3))
s3d.hole(plate, HOLE_DIAMETER, on=(-31.4, 25.3))
s3d.hole(plate, HOLE_DIAMETER, on=(-26.3, -27))