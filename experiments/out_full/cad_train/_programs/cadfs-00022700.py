import sand3d as s3d

DIAMETER = 23.0
HOLE_DIAMETER = 3.0
THICKNESS = 4.0

part = s3d.cylinder("Part", DIAMETER, THICKNESS)
s3d.hole(part, HOLE_DIAMETER, on=s3d.ring(6, 7.0))