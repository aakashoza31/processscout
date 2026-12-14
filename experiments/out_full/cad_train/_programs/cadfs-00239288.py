import sand3d as s3d
WIDTH = 50.0
HEIGHT = 43.0
DEPTH = 78.0
OUTER_CORNER_RADIUS = 3.0
WALL_THICKNESS = 2.0
TOP_HOLE_RADIUS = 11.0
TOP_HOLE_DEPTH = 3.1
NOTCH_WIDTH = WIDTH
NOTCH_HEIGHT = 23.0
NOTCH_DEPTH = 30.0
body = s3d.box("Body", WIDTH, HEIGHT, DEPTH)
s3d.fillet(body, OUTER_CORNER_RADIUS, edges="all")
# Opening passes through the full width and removes the lower 30 mm of the rear side.
notch = s3d.at(s3d.box("Lower opening", NOTCH_WIDTH + 4.0, NOTCH_HEIGHT, NOTCH_DEPTH), y=HEIGHT / 2 - NOTCH_HEIGHT / 2, z=0)
s3d.cut(body, notch)
s3d.hole(body, TOP_HOLE_RADIUS * 2, depth=TOP_HOLE_DEPTH, on=s3d.Frame((0, 0, DEPTH)).move(x=0, y=0))