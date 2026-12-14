import sand3d as s3d

HALF_WIDTH = 171.45
HALF_HEIGHT = 231.775
SIDE_HALF_HEIGHT = 104.775
TOP_LEFT_FLAT = 44.45
TOP_RIGHT_FLAT = 44.58
BOTTOM_LEFT_FLAT = 44.45
BOTTOM_RIGHT_FLAT = 44.24
DEPTH = 3.175

# PROFILE uses the measured source-sketch arc points, rounded to 0.01 mm.
PROFILE = [
    (0, HALF_HEIGHT),
    (-TOP_LEFT_FLAT, HALF_HEIGHT),
    s3d.arc(to=(-HALF_WIDTH, SIDE_HALF_HEIGHT), through=(-134.25, 194.58)),
    (-HALF_WIDTH, -SIDE_HALF_HEIGHT),
    s3d.arc(to=(-BOTTOM_LEFT_FLAT, -HALF_HEIGHT), through=(-134.25, -194.58)),
    (0, -HALF_HEIGHT),
    (BOTTOM_RIGHT_FLAT, -231.85),
    s3d.arc(to=(HALF_WIDTH, -104.85), through=(134.18, -194.72)),
    (HALF_WIDTH, SIDE_HALF_HEIGHT),
    s3d.arc(to=(TOP_RIGHT_FLAT, HALF_HEIGHT), through=(134.44, 194.52)),
]

s3d.extrude("ParametricSolid", s3d.poly(PROFILE), DEPTH)