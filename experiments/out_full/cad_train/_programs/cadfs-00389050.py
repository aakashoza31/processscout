import sand3d as s3d

OUTER_RADIUS = 10
BODY_HEIGHT = 25
SQUARE_WIDTH = 10
SQUARE_DEPTH = 8
TOOL_EXTENSION = 1

body = s3d.cylinder("CylindricalBody", 2 * OUTER_RADIUS, BODY_HEIGHT)
s3d.cut(body, s3d.box("SquareThroughCut", SQUARE_WIDTH, SQUARE_DEPTH, BODY_HEIGHT + 2 * TOOL_EXTENSION))