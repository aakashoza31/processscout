import sand3d as s3d

PART_DEPTH = 50.8
BORE_DIAMETER = 4.7752

# OUTLINE_POINTS are the measured XY vertices of the asymmetric hexagonal outline, rounded to 0.01 mm.
OUTLINE_POINTS = [(-0.05, 4.40), (3.79, 2.24), (3.83, -2.16), (0.05, -4.40), (-3.79, -2.24), (-3.83, 2.16)]

part = s3d.extrude("part", s3d.poly(OUTLINE_POINTS), PART_DEPTH)
s3d.hole(part, BORE_DIAMETER)