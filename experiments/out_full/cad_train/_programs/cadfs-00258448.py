import sand3d as s3d

HALF_WIDTH = 100
HALF_HEIGHT = 100
DEPTH = 85
LONGITUDINAL_CORNER_RADIUS = 15
END_EDGE_RADIUS = 5

body = s3d.extrude("Rounded_Block", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), DEPTH)
body = s3d.fillet(body, LONGITUDINAL_CORNER_RADIUS, edges="side")
body = s3d.fillet(body, END_EDGE_RADIUS, edges=("top", "bottom"))