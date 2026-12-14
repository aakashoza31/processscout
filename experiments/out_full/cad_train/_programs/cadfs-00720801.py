import sand3d as s3d

BASE_RADIUS = 59.93
BASE_DEPTH = 20.0
UPPER_DEPTH = 20.0

base = s3d.cylinder("Base", 2 * BASE_RADIUS, BASE_DEPTH)
# Measured XY vertices of the upper six-sided outline, in perimeter order.
upper_outline_points = [
    (13.59, -58.36),
    (-40.45, -42.86),
    (-54.05, 11.70),
    (-13.59, 50.76),
    (40.45, 35.25),
    (54.05, -19.31),
]
upper = s3d.extrude("UpperProfile", s3d.poly(upper_outline_points), UPPER_DEPTH)
upper = s3d.at(upper, z=BASE_DEPTH)
s3d.join(base, upper)