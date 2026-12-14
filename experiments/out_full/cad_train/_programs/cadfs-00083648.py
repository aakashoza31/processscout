import sand3d as s3d

HALF_WIDTH = 38.1
HALF_HEIGHT = 25.4
DEPTH = 30.0
PROFILE_HOLE_X = -17.78
PROFILE_HOLE_Y = 10.16
PROFILE_HOLE_RADIUS = 6.35
SIDE_HOLE_X = 15.2
SIDE_HOLE_Z = 13.0
SIDE_HOLE_RADIUS = 3.0
CORNER_FILLET_RADIUS = 3.0

body = s3d.box("Body", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, DEPTH)
s3d.fillet(body, CORNER_FILLET_RADIUS, edges="side")
s3d.hole(body, 2 * PROFILE_HOLE_RADIUS, on=(PROFILE_HOLE_X, PROFILE_HOLE_Y))
side_tool = s3d.at(s3d.cylinder("Side Hole Tool", 2 * SIDE_HOLE_RADIUS, 2 * HALF_HEIGHT + 2.0), x=SIDE_HOLE_X, y=HALF_HEIGHT + 1.0, z=SIDE_HOLE_Z, rx=90)
s3d.cut(body, side_tool)