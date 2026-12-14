import sand3d as s3d
OUTER_RADIUS = 50.0
INNER_RADIUS = 30.0
BASE_THICKNESS = 3.0
VENT_WIDTH = 4.0
VENT_HEIGHT = 12.0
VENT_COUNT = 12
ring = s3d.extrude("Ring", s3d.circle(OUTER_RADIUS * 2), BASE_THICKNESS)
s3d.hole(ring, INNER_RADIUS * 2)
vent_extra = OUTER_RADIUS * 0.02
vent_depth = VENT_WIDTH + vent_extra
vent_radius = OUTER_RADIUS - VENT_WIDTH / 2 + vent_extra / 2
vent_tool = s3d.box("Vent cutter", vent_depth, VENT_HEIGHT, BASE_THICKNESS + 2 * BASE_THICKNESS)
vent_frames = s3d.ring(VENT_COUNT, vent_radius)
vent_tools = s3d.at(vent_tool, on=vent_frames, z=BASE_THICKNESS / 2 - (BASE_THICKNESS + 2 * BASE_THICKNESS) / 2)
s3d.cut(ring, vent_tools)