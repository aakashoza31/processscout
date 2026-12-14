import sand3d as s3d

OUTER_WIDTH = 65.0
OUTER_HEIGHT = 30.0
CORNER_RADIUS = 3.0
EXTRUSION_DEPTH = 10.0
HOLE_DIAMETER = 2.5

plate = s3d.extrude("RoundedPlate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), EXTRUSION_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=[(-29.0, 11.0), (-29.5, -12.0), (29.0, 11.5), (29.5, -11.5)])