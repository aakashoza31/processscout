import sand3d as s3d

SIDE_LENGTH = 130.0
THICKNESS = 0.1

plate = s3d.extrude("TriangularExtrusion", s3d.poly([(0, 0), (-SIDE_LENGTH, 0), (0, SIDE_LENGTH)]), THICKNESS)
s3d.at(plate, x=SIDE_LENGTH / 2, y=-SIDE_LENGTH / 2)