import sand3d as s3d

BASE_LENGTH = 1880
BASE_WIDTH = 910
BASE_DEPTH = 500
FEATURE_X_MIN = 50
FEATURE_X_MAX = 400
FEATURE_Y_MIN = 105
FEATURE_Y_MAX = 805
FEATURE_HEIGHT = 100
BASE_EDGE_RADIUS = 50
FEATURE_EDGE_RADIUS = 25

base = s3d.extrude("Main body", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_DEPTH)
# Only three top perimeter edges are rounded in the reference.
s3d.fillet(base, BASE_EDGE_RADIUS, edges="top")
feature_length = FEATURE_X_MAX - FEATURE_X_MIN
feature_width = FEATURE_Y_MAX - FEATURE_Y_MIN
feature_center_x = (FEATURE_X_MIN + FEATURE_X_MAX) / 2 - BASE_LENGTH / 2
feature_center_y = (FEATURE_Y_MIN + FEATURE_Y_MAX) / 2 - BASE_WIDTH / 2
feature = s3d.at(s3d.extrude("Raised feature", s3d.rect(feature_length, feature_width), FEATURE_HEIGHT), x=feature_center_x, y=feature_center_y, z=BASE_DEPTH)
s3d.fillet(feature, FEATURE_EDGE_RADIUS, edges="top")
s3d.fillet(feature, FEATURE_EDGE_RADIUS, edges="side")
s3d.join(base, feature)