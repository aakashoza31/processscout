import sand3d as s3d

RADIUS = 76.2
DEPTH = 25.4
FILLET_RADIUS = 5.08
POCKET_DEPTH = 6.35
TOP_FACE_RADIUS = RADIUS - FILLET_RADIUS

body = s3d.cylinder("Body", 2 * RADIUS, DEPTH)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.pocket(body, s3d.circle(2 * TOP_FACE_RADIUS), depth=POCKET_DEPTH, on=body.face("top"))