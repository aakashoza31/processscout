import sand3d as s3d
HEIGHT = 60.0
BOTTOM_RADIUS = 20.0
TOP_RADIUS = 25.0
RIM_FILLET_RADIUS = 5.0
SLOT_LENGTH = 35.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 50.0
body = s3d.at(s3d.cone("Body", BOTTOM_RADIUS * 2, HEIGHT, d2=TOP_RADIUS * 2), z=RIM_FILLET_RADIUS)
s3d.fillet(body, RIM_FILLET_RADIUS, edges="top bottom")
s3d.pocket(body, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=body.face("bottom"))