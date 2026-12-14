import sand3d as s3d

OUTER_RADIUS = 5.25
HOLE_RADIUS = 3.525
LEFT_CENTER_X = -4.285
RIGHT_CENTER_X = 4.285
BODY_HEIGHT = 10.5
BODY_WIDTH = 10.5
BRIDGE_LENGTH = 8.57
RIGHT_HOLE_DEPTH = 9.0

link = s3d.cylinder("Connecting_link", BODY_WIDTH, BODY_HEIGHT)
s3d.at(link, x=LEFT_CENTER_X)
bridge = s3d.box("bridge", BRIDGE_LENGTH, BODY_WIDTH, BODY_HEIGHT)
s3d.join(link, bridge)
right_boss = s3d.cylinder("right_boss", BODY_WIDTH, BODY_HEIGHT)
s3d.at(right_boss, x=RIGHT_CENTER_X, y=OUTER_RADIUS, z=BODY_HEIGHT / 2, rx=90)
s3d.join(link, right_boss)
s3d.hole(link, HOLE_RADIUS * 2, on=(LEFT_CENTER_X, 0))
transverse = s3d.cylinder("transverse_tool", HOLE_RADIUS * 2, RIGHT_HOLE_DEPTH)
s3d.at(transverse, x=RIGHT_CENTER_X, y=OUTER_RADIUS, z=BODY_HEIGHT / 2, rx=90)
s3d.cut(link, transverse)