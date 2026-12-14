import sand3d as s3d

LOWER_RADIUS = 15.0
MIDDLE_RADIUS = 20.0
TOP_RADIUS = 15.0
BODY_HEIGHT = 40.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 6.0
SLOT_DEPTH = 4.0
CENTRAL_DETENT_RADIUS = 4.0
CENTRAL_DETENT_HEIGHT = 5.0

profile = [(0, 0), (LOWER_RADIUS, 0), (16.42, 2.19), (18.75, 7), (20, 14), (18.75, 21), (16.42, 25.81), (TOP_RADIUS, BODY_HEIGHT * 0.7), (0, BODY_HEIGHT * 0.7)]
body = s3d.revolve("body", profile)
detent = s3d.at(s3d.cylinder("detent", CENTRAL_DETENT_RADIUS * 2, CENTRAL_DETENT_HEIGHT), z=BODY_HEIGHT * 0.7)
s3d.join(body, detent)
cutter = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH + 2.0), z=BODY_HEIGHT * 0.5 - SLOT_DEPTH / 2)
s3d.cut(body, cutter)