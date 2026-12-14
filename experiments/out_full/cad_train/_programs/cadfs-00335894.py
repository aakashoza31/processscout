import sand3d as s3d

BASE_LEFT_TOP_X = -76.37
BASE_RIGHT_X = 76.58
BASE_LEFT_BOTTOM_X = -76.58
BASE_TOP_Y = 75.97
BASE_BOTTOM_Y = -75.97
UPPER_LEFT_TOP_X = -36.17
UPPER_RIGHT_TOP_X = 33.94
UPPER_RIGHT_BOTTOM_X = 35.76
UPPER_LEFT_BOTTOM_X = -29.5
UPPER_TOP_Y = 52.73
UPPER_BOTTOM_Y = -16.37
EXTRUSION_DEPTH = 25.4

base_profile = s3d.poly([(BASE_LEFT_TOP_X, BASE_TOP_Y), (BASE_RIGHT_X, BASE_TOP_Y), (BASE_RIGHT_X, BASE_BOTTOM_Y), (BASE_LEFT_BOTTOM_X, BASE_BOTTOM_Y)])
upper_profile = s3d.poly([(UPPER_LEFT_TOP_X, UPPER_TOP_Y), (UPPER_RIGHT_TOP_X, UPPER_TOP_Y), (UPPER_RIGHT_BOTTOM_X, UPPER_BOTTOM_Y), (UPPER_LEFT_BOTTOM_X, UPPER_BOTTOM_Y)])
base = s3d.extrude("base", base_profile, EXTRUSION_DEPTH)
low_section = s3d.at(base_profile, z=EXTRUSION_DEPTH)
high_section = s3d.at(upper_profile, z=EXTRUSION_DEPTH * 2)
top = s3d.loft("slope", low_section, high_section)
s3d.join(base, top)