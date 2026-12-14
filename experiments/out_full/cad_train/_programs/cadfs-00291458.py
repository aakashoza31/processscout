import sand3d as s3d

MAIN_RADIUS = 63.5
UPPER_RADIUS = 68.27
BOTTOM_Z = -42.31
SHOULDER_Z = 33.89
UPPER_EDGE_Z = 59.29
TOP_Z = 59.4

LOWER_HEIGHT = SHOULDER_Z - BOTTOM_Z
UPPER_HEIGHT = UPPER_EDGE_Z - SHOULDER_Z
TOTAL_HEIGHT = TOP_Z - BOTTOM_Z

body = s3d.cylinder("revolved_solid", MAIN_RADIUS * 2, TOTAL_HEIGHT)
body = s3d.at(body, z=0)
upper = s3d.cylinder("upper", UPPER_RADIUS * 2, UPPER_HEIGHT)
upper = s3d.at(upper, z=LOWER_HEIGHT)
s3d.join(body, upper)
