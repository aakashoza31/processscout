import sand3d as s3d

PIPE_LENGTH = 80.0
BASE_RADIUS = 20.0
TOP_RADIUS = 12.0
SEGMENT_HEIGHT = 10.0
NOTCH_DEPTH = 2.0
VENT_DIAMETER = 6.0
VENT_HEIGHT = 48.0
EDGE_CHAMFER = 0.5

pipe = s3d.revolve("Pipe", [(0, 0), (BASE_RADIUS, 0), (TOP_RADIUS, PIPE_LENGTH), (0, PIPE_LENGTH)])
slot = s3d.at(s3d.box("SlotCutter", NOTCH_DEPTH, BASE_RADIUS * 2, PIPE_LENGTH), x=BASE_RADIUS - NOTCH_DEPTH / 2, y=-BASE_RADIUS, z=0)
s3d.cut(pipe, slot)
radius_at_vent = BASE_RADIUS + (TOP_RADIUS - BASE_RADIUS) * VENT_HEIGHT / PIPE_LENGTH
vent = s3d.at(s3d.cylinder("VentCutter", VENT_DIAMETER, PIPE_LENGTH * 0.3), x=radius_at_vent, z=0)
s3d.cut(pipe, vent)
s3d.chamfer(pipe, EDGE_CHAMFER, edges="top")
