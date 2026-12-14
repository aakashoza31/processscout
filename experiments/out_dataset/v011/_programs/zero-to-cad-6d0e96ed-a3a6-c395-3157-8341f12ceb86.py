import sand3d as s3d

WIDTH = 50
DEPTH = 30
HEIGHT = 5
HOLE_DIAMETER = 5
FILLET_RADIUS = 1

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.hole(plate, HOLE_DIAMETER)
s3d.soften(plate, FILLET_RADIUS, angle=30)