import sand3d as s3d

LENGTH = 77.3
WIDTH = 25.4
THICKNESS = 2.0
CORNER_RADIUS = 5.0
HOLE_DIAMETER = 5.5

plate = s3d.extrude("RoundedPlate", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(-LENGTH / 2 + 10.0, 0), (-LENGTH / 2 + 40.0, 0), (-LENGTH / 2 + 60.0, 0)])