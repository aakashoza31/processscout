import sand3d as s3d

LENGTH = 370.0
HEIGHT = 30.0
THICKNESS = 30.0
HOLE_DIAMETER = 5.0

part = s3d.box("Part", LENGTH, HEIGHT, THICKNESS)
s3d.hole(part, HOLE_DIAMETER, on=[(-175.0, 5.0), (-175.0, -5.0), (-165.0, 5.0), (-165.0, -5.0)])