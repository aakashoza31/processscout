import sand3d as s3d

CLAMP_HEIGHT = 70.0
BODY_RADIUS = 20.0
BODY_THICKNESS = 4.0
SHOULDER_RADIUS = 3.0
PIN_HOLE_DIAMETER = 5.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 2.0

body = s3d.revolve("ClampBody", [(0, 0), (BODY_RADIUS, 0), (BODY_RADIUS, CLAMP_HEIGHT - SHOULDER_RADIUS), (BODY_RADIUS - SHOULDER_RADIUS, CLAMP_HEIGHT), (0, CLAMP_HEIGHT)])
cavity_depth = CLAMP_HEIGHT - 2 * BODY_THICKNESS
cavity = s3d.at(s3d.cylinder("InteriorCutter", 2 * (BODY_RADIUS - BODY_THICKNESS), cavity_depth), z=BODY_THICKNESS)
s3d.cut(body, cavity)
hole_tool = s3d.at(s3d.cylinder("PinHoleCutter", PIN_HOLE_DIAMETER, CLAMP_HEIGHT + 2 * BODY_THICKNESS), z=-BODY_THICKNESS)
s3d.cut(body, hole_tool)
rib = s3d.at(s3d.cylinder("UpperRib", 2 * (BODY_RADIUS + RIB_THICKNESS), RIB_HEIGHT), z=CLAMP_HEIGHT - RIB_HEIGHT)
s3d.join(body, rib)