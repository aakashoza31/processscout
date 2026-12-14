import sand3d as s3d

BASE_WIDTH = 107.95
BASE_DEPTH = 31.75
BASE_HEIGHT = 31.75
RAISED_WIDTH = 15.875
OUTER_RADIUS = 15.875
FEATURE_HEIGHT = 25.4

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
raised = s3d.at(s3d.box("RaisedRegion", RAISED_WIDTH, BASE_DEPTH, FEATURE_HEIGHT), x=-46.0375, z=BASE_HEIGHT)
round_region = s3d.at(s3d.cylinder("CircularRegion", OUTER_RADIUS * 2, FEATURE_HEIGHT), x=-38.1, z=BASE_HEIGHT)
s3d.join(raised, round_region)