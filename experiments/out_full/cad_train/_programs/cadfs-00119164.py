import sand3d as s3d

PLATE_WIDTH = 126
PLATE_HEIGHT = 50
PLATE_DEPTH = 12.7
HOLE_DIAMETER = 3.5

plate = s3d.extrude("Perforated plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=[(-38, 0), (-3, 0), (22, 0), (38, 0)])