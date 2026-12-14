import sand3d as s3d

WIDTH = 38.1
HEIGHT = 25.4
CORNER_RADIUS = 2.54
THICKNESS = 6.35
HOLE_RADIUS = 4.7625
HOLE_SPACING = 15.24

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(2, HOLE_SPACING / 2).turn(rz=90))