import sand3d as s3d
import math
OUTER_RADIUS = 13.25
BODY_HEIGHT = 10.0
NOTCH_CENTER_Y = 15.25
NOTCH_RADIUS = 2.27
EDGE_FILLET_RADIUS = 1.0
POCKET_RADIUS = 10.25
POCKET_DEPTH = 5.0
body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_HEIGHT)
notch = s3d.cylinder("notch", NOTCH_RADIUS * 2, BODY_HEIGHT + 2)
notch = s3d.at(notch, y=NOTCH_CENTER_Y, z=-1)
body = s3d.cut(body, notch)
s3d.fillet(body, EDGE_FILLET_RADIUS, edges="top bottom")
s3d.pocket(body, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=body.face("top"))