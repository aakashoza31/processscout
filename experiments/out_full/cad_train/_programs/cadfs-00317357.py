import sand3d as s3d

BODY_RADIUS = 25.4
BODY_BOTTOM = -45.72
BODY_TOP = 30.48
BODY_HEIGHT = BODY_TOP - BODY_BOTTOM
POST_HALF_WIDTH = 6.35
POST_HEIGHT = 25.4
SLOT_DEPTH = 58.42
# Angled slot outline vertices in the YZ plane, rounded to 0.01 mm.
SLOT_OUTLINE = [(-37.61, 25.4), (45.27, -13.25), (38.83, -27.06), (-44.05, 11.59)]
CUT_CIRCLE_CENTER_X = 30.54
CUT_CIRCLE_CENTER_Z = -49.47
CUT_CIRCLE_RADIUS = 40.64
CUT_CIRCLE_DEPTH = 87.884

body = s3d.cylinder("Body", 2 * BODY_RADIUS, BODY_HEIGHT)
post = s3d.at(s3d.box("Post", 2 * POST_HALF_WIDTH, 2 * POST_HALF_WIDTH, POST_HEIGHT), z=BODY_HEIGHT)
s3d.join(body, post)
slot_profile = s3d.poly(SLOT_OUTLINE)
slot_frame = s3d.Frame((-BODY_RADIUS - 1, 0, -BODY_BOTTOM), normal=(1, 0, 0), up=(0, 0, 1))
slot = s3d.extrude("AngledSlot", slot_profile, 2 * BODY_RADIUS + 2, on=slot_frame)
s3d.cut(body, slot)
circle_cutter = s3d.at(s3d.cylinder("CircularCut", 2 * CUT_CIRCLE_RADIUS, CUT_CIRCLE_DEPTH), x=CUT_CIRCLE_CENTER_X, y=CUT_CIRCLE_DEPTH / 2, z=CUT_CIRCLE_CENTER_Z - BODY_BOTTOM, rx=90)
s3d.cut(body, circle_cutter)