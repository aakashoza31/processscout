import sand3d as s3d

BASE_X_MIN = -681.2
BASE_X_MAX = 678.8
BASE_Y_MIN = -546.68
BASE_Y_MAX = 513.32
BASE_HEIGHT = 25.0
UPPER_DEPTH = 550.0
OVERLAP = 0.001

base_width = BASE_X_MAX - BASE_X_MIN
base_depth = BASE_Y_MAX - BASE_Y_MIN
center_x = (-684.74 + 679.96) / 2
center_y = (-553.24 + 520.71) / 2
base = s3d.extrude("Base", s3d.rect(base_width, base_depth), BASE_HEIGHT)
base = s3d.at(base, x=(BASE_X_MIN + BASE_X_MAX) / 2 - center_x, y=(BASE_Y_MIN + BASE_Y_MAX) / 2 - center_y, z=UPPER_DEPTH)
# Source sketch outline coordinates, rounded to 0.01 mm and translated to the combined box centre.
PROFILE_POINTS = [
    (-121.49 - center_x, -547.14 - center_y),
    (-121.49 - center_x, -507.62 - center_y),
    (-626.58 - center_x, -507.62 - center_y),
    (-626.58 - center_x, 468.02 - center_y),
    (634.54 - center_x, 468.02 - center_y),
    (634.54 - center_x, -51.70 - center_y),
    (679.96 - center_x, -51.70 - center_y),
    (679.96 - center_x, 520.71 - center_y),
    (-684.74 - center_x, 520.71 - center_y),
    (-684.74 - center_x, -553.24 - center_y),
]
upper = s3d.extrude("UpperProfile", s3d.poly(PROFILE_POINTS), UPPER_DEPTH + OVERLAP)
s3d.join(base, upper)