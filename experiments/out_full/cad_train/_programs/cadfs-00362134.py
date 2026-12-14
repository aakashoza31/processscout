import sand3d as s3d

PLATE_WIDTH = 50.0
PLATE_THICKNESS = 0.5
FEATURE_HEIGHT = 25.0
BLOCK_MIN = 15.0
BLOCK_MAX = 25.0
LARGE_POST_X = -18.0
LARGE_POST_Y = 18.0
LARGE_POST_RADIUS = 5.0
SMALL_POST_X = -18.0
SMALL_POST_Y = -18.0
SMALL_POST_RADIUS = 2.5

# Rounded sketch coordinates for the closed spline-raised region.
SPLINE_PROFILE_POINTS = [(0, -13.19), (14.80, 0), (18.61, -1.56), (19.21, -9.45), (20.68, -12.99), (17.67, -15.00)] + [(15.06, -11.79), (11.79, -12.32), (8.98, -14.40), (5.24, -14.00), (4.57, -13.53), (2.63, -13.26), (0, -15.27)]

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_WIDTH, PLATE_THICKNESS)
block = s3d.at(s3d.box("RaisedBlock", BLOCK_MAX - BLOCK_MIN, 25.0 - 15.0, FEATURE_HEIGHT), x=(BLOCK_MIN + BLOCK_MAX) / 2, y=(15.0 + 25.0) / 2, z=PLATE_THICKNESS)
large_post = s3d.at(s3d.cylinder("LargePost", LARGE_POST_RADIUS * 2, FEATURE_HEIGHT), x=LARGE_POST_X, y=LARGE_POST_Y, z=PLATE_THICKNESS)
small_post = s3d.at(s3d.cylinder("SmallPost", SMALL_POST_RADIUS * 2, FEATURE_HEIGHT), x=SMALL_POST_X, y=SMALL_POST_Y, z=PLATE_THICKNESS)
profile = s3d.spline(SPLINE_PROFILE_POINTS, closed=True)
spline_region = s3d.extrude("SplineExtrusion", profile, FEATURE_HEIGHT, both=True)
spline_region = s3d.at(spline_region, z=PLATE_THICKNESS + FEATURE_HEIGHT / 2)
s3d.join(plate, block, large_post, small_post, spline_region)