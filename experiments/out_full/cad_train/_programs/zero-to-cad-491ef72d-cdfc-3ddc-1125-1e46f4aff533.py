import sand3d as s3d

BASE_RADIUS = 12.0
BODY_HEIGHT = 40.0
TIP_RADIUS = 3.0
TIP_HEIGHT = 8.0
TIP_FILLET = 1.0
VENT_WIDTH = 2.0
VENT_HEIGHT = 10.0
VENT_DEPTH = 4.0
VENT_OFFSET = 20.0
CHAMFER_DISTANCE = 0.5

bottom_radius = BASE_RADIUS - CHAMFER_DISTANCE
tip_z = BODY_HEIGHT + TIP_HEIGHT
sprue = s3d.revolve("sprue", [
    (0, 0),
    (bottom_radius, 0),
    (BASE_RADIUS, CHAMFER_DISTANCE),
    (BASE_RADIUS, BODY_HEIGHT),
    (3.2842, 47.747),
    (3.0, 48.0),
    (0, tip_z),
])
vent_tool = s3d.at(s3d.box("vent cutter", VENT_DEPTH, VENT_WIDTH, VENT_HEIGHT), x=BASE_RADIUS - VENT_DEPTH / 2, z=VENT_OFFSET)
s3d.cut(sprue, vent_tool)