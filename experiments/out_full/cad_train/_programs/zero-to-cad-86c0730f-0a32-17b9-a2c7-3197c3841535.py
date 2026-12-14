import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 15.0
POST_RADIUS = 8.0
POST_HEIGHT = 12.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 36.0
SLOT_DEPTH = 8.0
SLOT_COUNT = 4
CHAMFER_DIST = 0.5
SIDE_HOLE_RADIUS = 2.0
SIDE_HOLE_OFFSET = 5.0

slot_radius = POST_RADIUS + (KNOB_RADIUS - POST_RADIUS) / 2
base = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
post = s3d.at(s3d.cylinder("Post", POST_RADIUS * 2, POST_HEIGHT), z=KNOB_HEIGHT)
s3d.join(base, post)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH)
slot_frames = [s3d.Frame((slot_radius, 0, 0)), s3d.Frame((0, slot_radius, 0)), s3d.Frame((-slot_radius, 0, 0)), s3d.Frame((0, -slot_radius, 0))]
slot_tools = s3d.at(slot_tool, on=slot_frames, z=KNOB_HEIGHT + POST_HEIGHT - SLOT_DEPTH)
s3d.cut(base, slot_tools)
s3d.hole(base, SIDE_HOLE_RADIUS * 2, on=s3d.Frame((KNOB_RADIUS - SIDE_HOLE_OFFSET, 0, KNOB_HEIGHT)))
s3d.chamfer(base, CHAMFER_DIST, angle=30)