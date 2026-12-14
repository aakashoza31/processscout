import sand3d as s3d

WIDTH = 127
HEIGHT = 38.1
THICKNESS = 11.43
CORNER_RADIUS = 19.05
HOLE_DIAMETER = 12.7
HOLE_PITCH = 88.9

plate = s3d.extrude("CapsulePlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_PITCH))
