import sand3d as s3d

SQUARE_HALF = 35.0
LOWER_HEIGHT = 123.0
UPPER_HEIGHT = 27.0
LOWER_CIRCLE_RADIUS = 27.5
UPPER_CIRCLE_RADIUS = 35.0
WAIST_HEIGHT = 82.0
WAIST_HALF = 28.5

base = s3d.rect(SQUARE_HALF * 2, SQUARE_HALF * 2)
waist = s3d.superellipse(WAIST_HALF * 2, WAIST_HALF * 2, n=4)
lower = s3d.circle(LOWER_CIRCLE_RADIUS * 2)
upper = s3d.circle(UPPER_CIRCLE_RADIUS * 2)
body = s3d.loft("ParametricLoft", s3d.at(base, z=0), s3d.at(waist, z=WAIST_HEIGHT), s3d.at(lower, z=LOWER_HEIGHT), s3d.at(upper, z=LOWER_HEIGHT + UPPER_HEIGHT))