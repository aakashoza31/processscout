import sand3d as s3d
import math
OUTER_RADIUS = 40.0
INNER_RADIUS = 25.0
HEIGHT = 12.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 6.0
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 8.0
HOLE_COUNT = 6
RIB_WIDTH = 5.0
MID_RADIUS = (INNER_RADIUS + OUTER_RADIUS) / 2.0
RADIAL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
body = s3d.cylinder("ring", 2 * OUTER_RADIUS, HEIGHT)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, HEIGHT), x=OUTER_RADIUS + TAB_WIDTH / 2)
rib = s3d.at(s3d.box("rib", RADIAL_THICKNESS, RIB_WIDTH, HEIGHT), x=MID_RADIUS)
s3d.join(body, tab, rib)
s3d.cut(body, s3d.cylinder("clearance", 2 * INNER_RADIUS, HEIGHT + HEIGHT / 1000))
s3d.fillet(body, FILLET_RADIUS, edges="bottom")
s3d.hole(body, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.ring(HOLE_COUNT, MID_RADIUS))