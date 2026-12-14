import sand3d as s3d
import math

BASE_RADIUS = 30.0
BASE_THICKNESS = 6.0
BASE_OFFSET = 25.0
TAB_OUTER_X = -33.0
TAB_OUTER_HALF_WIDTH = 1.0
TAB_INNER_RADIUS = BASE_RADIUS - 0.01
TAB_ANGLE = math.asin(1.91 / BASE_RADIUS)

# Named sketch contour: its vertices are source sketch coordinates shifted +1.5 mm and rounded to 0.01 mm.
BASE_X = 1.5
TAB_PROFILE = [
    (-31.50, -1.00),
    (-30.01, -1.57),
    (-28.44, -1.91),
    s3d.arc(center=(BASE_X, 0), r=TAB_INNER_RADIUS, start=180 + math.degrees(TAB_ANGLE), end=180 - math.degrees(TAB_ANGLE)),
    (-28.44, 1.91),
    (-30.01, 1.57),
    (-31.50, 1.00),
]
base = s3d.at(s3d.cylinder("base", BASE_RADIUS * 2, BASE_THICKNESS), x=BASE_X)
tab = s3d.extrude("tab", s3d.poly(TAB_PROFILE), BASE_THICKNESS)
s3d.join(base, tab)