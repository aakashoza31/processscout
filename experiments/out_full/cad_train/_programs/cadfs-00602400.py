import sand3d as s3d

LONG_LENGTH = 2560.32
SHORT_LEG_WIDTH = 609.6
FULL_WIDTH = 1371.6
LEG_DEPTH = 609.6
BODY_HEIGHT = 914.4
BASE_Z = 30.48
SINK_X_MIN = 101.62
SINK_X_MAX = 545.49
SINK_WIDTH = SINK_X_MAX - SINK_X_MIN
SINK_DEPTH = 216.408

# L outline translated from the source plan so its bounding box is centred.
outline = [
    (-FULL_WIDTH / 2, -LONG_LENGTH / 2),
    (-FULL_WIDTH / 2 + SHORT_LEG_WIDTH, -LONG_LENGTH / 2),
    (-FULL_WIDTH / 2 + SHORT_LEG_WIDTH, LONG_LENGTH / 2 - LEG_DEPTH),
    (FULL_WIDTH / 2, LONG_LENGTH / 2 - LEG_DEPTH),
    (FULL_WIDTH / 2, LONG_LENGTH / 2),
    (-FULL_WIDTH / 2, LONG_LENGTH / 2),
]
body = s3d.extrude("Cabinet", s3d.poly(outline), BODY_HEIGHT)
# Source Y limits of the two sink basins, rounded to 0.01 mm.
SINK_Y_RANGES = [(-1110.68, -736.90), (-1519.51, -1180.77)]
for y_min, y_max in SINK_Y_RANGES:
    sink_profile = s3d.rect(SINK_WIDTH, y_max - y_min)
    body = s3d.pocket(body, sink_profile, depth=SINK_DEPTH, on=s3d.Frame((SINK_X_MIN - FULL_WIDTH / 2 + SINK_WIDTH / 2, (y_min + y_max) / 2 + LONG_LENGTH / 2, BODY_HEIGHT)))