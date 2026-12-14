import sand3d as s3d

PART_HEIGHT = 387.35 * 2
PART_WIDTH = 6.1 - (-32.0)
PART_DEPTH = 19.05
LEFT_X = -32.0
RIGHT_X = 6.1
RECESS_LEFT = -6.6
RECESS_RIGHT = -0.254
RECESS_DEPTH = 6.35
X_CENTER = (LEFT_X + RIGHT_X) / 2
HALF_WIDTH = PART_WIDTH / 2

# Cross-section coordinates in the X/Z plane, translated to the centred width.
PROFILE = [
    (-HALF_WIDTH, 0),
    (HALF_WIDTH, 0),
    (HALF_WIDTH, PART_DEPTH),
    (RECESS_RIGHT - X_CENTER, PART_DEPTH),
    (RECESS_RIGHT - X_CENTER, PART_DEPTH - RECESS_DEPTH),
    (RECESS_LEFT - X_CENTER, PART_DEPTH - RECESS_DEPTH),
    (RECESS_LEFT - X_CENTER, PART_DEPTH),
    (-HALF_WIDTH, PART_DEPTH),
]

part = s3d.extrude("recessed_tall_prism", s3d.poly(PROFILE), PART_HEIGHT, on=s3d.Frame((0, PART_HEIGHT / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))