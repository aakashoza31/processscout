import sand3d as s3d

BASE_RADIUS = 7.0
BASE_DEPTH = 4.0
RECESS_RADIUS = 3.6
RECESS_DEPTH = 3.0
POST_RADIUS = 3.2
POST_HEIGHT = 12.0
BORE_RADIUS = 1.6
SLOT_DEPTH = 10.0
SLOT_Y_CENTER = (0.639 + -0.561) / 2.0
SLOT_WIDTH_Y = 0.639 - -0.561
SLOT_X_MIN = -5.54
SLOT_X_MAX = 5.29
BOTTOM_CHAMFER = 0.75
TOP_CHAMFER = 0.75
RECESS_CHAMFER = 2.0

base = s3d.cylinder("Parametric solid", BASE_RADIUS * 2, BASE_DEPTH)
s3d.chamfer(base, BOTTOM_CHAMFER, edges="bottom", angle=30)
s3d.pocket(base, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=base.face("top"))
post = s3d.cylinder("Post", POST_RADIUS * 2, POST_HEIGHT)
post = s3d.chamfer(post, TOP_CHAMFER, edges="top", angle=30)
post = s3d.at(post, z=BASE_DEPTH)
s3d.join(base, post)
s3d.hole(base, BORE_RADIUS * 2)
slot = s3d.box("Post slot", SLOT_X_MAX - SLOT_X_MIN, SLOT_WIDTH_Y, SLOT_DEPTH + 2.0)
slot = s3d.at(slot, x=(SLOT_X_MIN + SLOT_X_MAX) / 2.0, y=SLOT_Y_CENTER, z=BASE_DEPTH + POST_HEIGHT - SLOT_DEPTH / 2.0 - (SLOT_DEPTH + 2.0) / 2.0)
s3d.cut(base, slot)