import sand3d as s3d

SIDE_LENGTH = 120
THICKNESS = 2
CORNER_RADIUS = 5

plate = s3d.extrude("RoundedSquarePlate", s3d.rect(SIDE_LENGTH, SIDE_LENGTH, r=CORNER_RADIUS), THICKNESS)