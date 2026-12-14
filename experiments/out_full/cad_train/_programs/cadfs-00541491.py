import sand3d as s3d
LENGTH = 50.0
HEIGHT = 14.0
THICKNESS = 25.0
CORNER_RADIUS = 5.0
LEFT_CUT_WIDTH = 15.0
RIGHT_CUT_START = 35.0
CUT_DEPTH = 14.0
MOUNT_HOLE_RADIUS = 2.0
LEFT_HOLE_X = 7.0
LEFT_HOLE_Y = 7.0
RIGHT_HOLE_X = 43.0
RIGHT_HOLE_Y = 6.85
CROSS_HOLE_RADIUS = 3.0
CROSS_HOLE_Y = 7.31
CROSS_HOLE_Z = 12.5
body = s3d.extrude("Body", s3d.rect(LENGTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
left_relief = s3d.at(s3d.box("Left relief", LEFT_CUT_WIDTH, HEIGHT, CUT_DEPTH), x=-LENGTH / 2 + LEFT_CUT_WIDTH / 2, y=0)
right_width = LENGTH - RIGHT_CUT_START
right_relief = s3d.at(s3d.box("Right relief", right_width, HEIGHT, CUT_DEPTH), x=RIGHT_CUT_START + right_width / 2 - LENGTH / 2, y=0)
s3d.cut(body, left_relief, right_relief)
s3d.hole(body, MOUNT_HOLE_RADIUS * 2, on=[(-LENGTH / 2 + LEFT_HOLE_X, LEFT_HOLE_Y - HEIGHT / 2), (LENGTH / 2 - (LENGTH - RIGHT_HOLE_X), RIGHT_HOLE_Y - HEIGHT / 2)])
cross_tool = s3d.at(s3d.cylinder("Cross bore", CROSS_HOLE_RADIUS * 2, LENGTH + 2), x=0, y=CROSS_HOLE_Y - HEIGHT / 2, z=CROSS_HOLE_Z, ry=90)
s3d.cut(body, cross_tool)