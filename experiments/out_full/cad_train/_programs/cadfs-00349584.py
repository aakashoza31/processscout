import sand3d as s3d

BASE_HALF_WIDTH = 12.0
BASE_DEPTH = 10.5
BASE_HEIGHT = 3.0
UPPER_HALF_WIDTH = 8.25
UPPER_HEIGHT = 6.0
FILLET_RADIUS = 1.5
NOTCH_RADIUS = 1.5

base = s3d.box("base", 2 * BASE_HALF_WIDTH, BASE_DEPTH, BASE_HEIGHT)
profile = s3d.poly([
    (-UPPER_HALF_WIDTH, 0),
    (UPPER_HALF_WIDTH, 0),
    (UPPER_HALF_WIDTH, UPPER_HEIGHT - FILLET_RADIUS),
    s3d.arc(center=(UPPER_HALF_WIDTH - FILLET_RADIUS, UPPER_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (-UPPER_HALF_WIDTH + FILLET_RADIUS, UPPER_HEIGHT),
    s3d.arc(center=(-UPPER_HALF_WIDTH + FILLET_RADIUS, UPPER_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (-UPPER_HALF_WIDTH, 0),
])
upper = s3d.extrude("upper", profile, BASE_DEPTH)
upper = s3d.at(upper, rx=90, y=BASE_DEPTH / 2, z=BASE_HEIGHT)
solid = s3d.join(base, upper)
s3d.hole(solid, 2 * NOTCH_RADIUS, on=s3d.Frame((0, -BASE_DEPTH / 2, BASE_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)), depth=BASE_DEPTH / 2)
s3d.at(solid, y=-BASE_DEPTH / 2)