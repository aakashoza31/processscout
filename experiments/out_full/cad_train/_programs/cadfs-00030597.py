import sand3d as s3d
import math
LOBE_RADIUS = 5.0
LOBE_OFFSET = 5.1
HOLE_RADIUS = 2.6
WEB_HALF_WIDTH = 3.2
WEB_HALF_HEIGHT = 1.25
SLOT_HALF_WIDTH = 2.6
SLOT_TOP_Y = -3.35
SLOT_BOTTOM_Y = -5.85
DEPTH = 6.0
EDGE_FILLET_RADIUS = 1.0
SLOT_TOP_FILLET_RADIUS = 1.5
upper = s3d.at(s3d.extrude("upper lobe", s3d.circle(2 * LOBE_RADIUS), DEPTH), y=LOBE_OFFSET)
lower = s3d.at(s3d.extrude("lower lobe", s3d.circle(2 * LOBE_RADIUS), DEPTH), y=-LOBE_OFFSET)
web = s3d.extrude("web", s3d.rect(2 * WEB_HALF_WIDTH, 2 * WEB_HALF_HEIGHT), DEPTH)
plate = s3d.join(upper, lower, web)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(0, LOBE_OFFSET))
slot = s3d.at(s3d.extrude("slot tool", s3d.rect(2 * SLOT_HALF_WIDTH, SLOT_TOP_Y - SLOT_BOTTOM_Y), DEPTH + 2), y=(SLOT_TOP_Y + SLOT_BOTTOM_Y) / 2, z=-1)
s3d.cut(plate, slot)
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="top bottom")