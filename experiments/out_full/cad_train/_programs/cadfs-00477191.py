import sand3d as s3d

HEIGHT = 2.0
HOLE_DIAMETER = 2.5
CORNER_RADIUS = 0.5

# The six source sketch vertices, scaled by one half; y values are reduced to match the beveled outline's measured span.
OUTLINE = [(2.51, -1.39), (0.02, -2.82), (-2.49, -1.42), (-2.51, 1.39), (-0.02, 2.82), (2.49, 1.42)]

part = s3d.extrude("Part", s3d.poly(OUTLINE, fillet=CORNER_RADIUS), HEIGHT)
s3d.hole(part, HOLE_DIAMETER)