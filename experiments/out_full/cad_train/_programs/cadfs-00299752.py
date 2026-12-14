import sand3d as s3d

SIDE_LENGTH = 200.0
THICKNESS = 5.0

plate = s3d.extrude("ExtrudedSquare", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), THICKNESS)
