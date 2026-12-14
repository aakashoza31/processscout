import sand3d as s3d
import math
OUTER_RADIUS = 34.02
OUTER_SIDES = 8
OUTER_DEPTH = 152.4
INNER_DEPTH = 173.99
# Measured XY coordinates, rounded to 0.01 mm, of the irregular seven-sided inner-prism outline.
INNER_VERTICES = [(-19.55, 11.19), (-3.44, 22.27), (15.26, 16.57), (22.47, -1.60), (12.76, -18.57), (-6.56, -21.55), (-20.94, -8.31)]
outer = s3d.extrude("OuterPrism", s3d.polygon(OUTER_SIDES, 2 * OUTER_RADIUS), OUTER_DEPTH, on=s3d.Frame((0, 0, INNER_DEPTH - OUTER_DEPTH)))
inner = s3d.extrude("InnerPrism", s3d.poly(INNER_VERTICES), INNER_DEPTH)
s3d.join(outer, inner)