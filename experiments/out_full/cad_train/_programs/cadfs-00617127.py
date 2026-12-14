import sand3d as s3d

BASE_X = -39.55
BASE_Y = -6.04
BASE_WIDTH = 40.0
BASE_HEIGHT = 60.0
UPPER_X = -20.0
UPPER_Y = 35.17
UPPER_WIDTH = 20.0
UPPER_HEIGHT = 20.0
EXTRUSION_DEPTH = 20.0
OFFSET_DISTANCE = 25.0

base = s3d.box("FeatureSolid", BASE_WIDTH, BASE_HEIGHT, EXTRUSION_DEPTH)
base = s3d.at(base, x=0, y=0, z=0)
upper = s3d.box("UpperBlock", UPPER_WIDTH, UPPER_HEIGHT, EXTRUSION_DEPTH)
upper = s3d.at(upper, x=UPPER_X + UPPER_WIDTH / 2 - (BASE_X + BASE_WIDTH / 2), y=UPPER_Y + UPPER_HEIGHT / 2 - (BASE_Y + BASE_HEIGHT / 2), z=EXTRUSION_DEPTH)
s3d.join(base, upper)