import sand3d as s3d
import math
OUTER_DIAMETER = 2.0 * 11.74
BODY_DEPTH = 7.366
OUTER_FILLET_RADIUS = 4.29
RECESS_DIAMETER = 2.0 * 5.7912
RECESS_DEPTH = 0.762
HANDLE_RADIUS = 1.88
HANDLE_LENGTH = 57.912
HANDLE_CENTER_OFFSET = 3.07
body = s3d.cylinder("Body", OUTER_DIAMETER, BODY_DEPTH)
s3d.fillet(body, OUTER_FILLET_RADIUS, edges=["top", "bottom"])
s3d.hole(body, RECESS_DIAMETER, depth=RECESS_DEPTH, on=body.face("top"))
body = s3d.transform(body, x=-HANDLE_LENGTH / 2)
handle = s3d.at(s3d.cylinder("Handle", 2 * HANDLE_RADIUS, HANDLE_LENGTH), x=-HANDLE_LENGTH / 2, z=HANDLE_CENTER_OFFSET, ry=90)
s3d.join(body, handle)