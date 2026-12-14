import sand3d as s3d

LOWER_RADIUS = 20.0
UPPER_RADIUS = 12.0
STEP_RADIUS = 30.0
CAP_HEIGHT = 40.0
STEP_HEIGHT = 10.0
RIDGE_RADIUS = 8.0
RIDGE_HEIGHT = 5.0
VENT_SLOT_WIDTH = 10.0
VENT_SLOT_LENGTH = 20.0
VENT_SLOT_DEPTH = 5.0
CHAMFER_DISTANCE = 2.0

side = s3d.spline([(LOWER_RADIUS, 0), (STEP_RADIUS, STEP_HEIGHT), (UPPER_RADIUS, CAP_HEIGHT)], tangents=((1, 1), (-0.6, 1)))
profile = s3d.poly([(0, 0), (LOWER_RADIUS, 0), side, (UPPER_RADIUS, CAP_HEIGHT), (0, CAP_HEIGHT)])
body = s3d.revolve("Body", profile)
slot = s3d.box("Vent slot cutter", VENT_SLOT_DEPTH, VENT_SLOT_LENGTH, VENT_SLOT_WIDTH + LOWER_RADIUS)
slot = s3d.at(slot, x=STEP_RADIUS - VENT_SLOT_DEPTH / 2, y=CAP_HEIGHT / 2, z=VENT_SLOT_WIDTH / 2)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
