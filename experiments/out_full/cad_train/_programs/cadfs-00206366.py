import sand3d as s3d

BODY_RADIUS = 6.35
BODY_HEIGHT = 50.8
MAIN_HOLE_RADIUS = 3.97
MAIN_HOLE_HEIGHT = 25.4
LOWER_HOLE_RADIUS = 3.81
LOWER_HOLE_HEIGHT = 6.35
CUT_LENGTH = 25.4

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_HEIGHT)
main_tool = s3d.at(s3d.cylinder("Middle bore tool", MAIN_HOLE_RADIUS * 2, CUT_LENGTH), x=-CUT_LENGTH / 2, z=MAIN_HOLE_HEIGHT, ry=90)
s3d.cut(body, main_tool)
lower_tool = s3d.at(s3d.cylinder("Lower bore tool", LOWER_HOLE_RADIUS * 2, CUT_LENGTH), x=-CUT_LENGTH / 2, z=LOWER_HOLE_HEIGHT, ry=90)
s3d.cut(body, lower_tool)