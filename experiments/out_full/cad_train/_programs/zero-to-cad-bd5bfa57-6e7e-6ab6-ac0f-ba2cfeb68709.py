import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
OUTER_CHAMFER = 2.0
HEX_OUTER_RADIUS = 30.0
HEX_INNER_RADIUS = 25.0
HEX_FRAME_HEIGHT = 8.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 10.0
SCREW_HOLE_DIAMETER = 4.0
EDGE_MARGIN = 10.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=OUTER_CHAMFER), BASE_THICKNESS)
outer_frame = s3d.extrude("outer hex", s3d.polygon(6, HEX_OUTER_RADIUS), HEX_FRAME_HEIGHT, on=base.face("top"))
s3d.join(base, outer_frame)
s3d.pocket(base, s3d.polygon(6, HEX_INNER_RADIUS), depth=HEX_FRAME_HEIGHT, on=base.face("top"))
slot_center = HEX_OUTER_RADIUS / 2 - SLOT_LENGTH / 2
slot_tool = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + HEX_FRAME_HEIGHT * 2), z=BASE_THICKNESS)
slots = s3d.at(slot_tool, on=s3d.ring(6, slot_center))
s3d.cut(base, slots)
hole_positions = [(BASE_LENGTH / 2 - EDGE_MARGIN, BASE_WIDTH / 2 - EDGE_MARGIN), (BASE_LENGTH / 2 - EDGE_MARGIN, -BASE_WIDTH / 2 + EDGE_MARGIN), (-BASE_LENGTH / 2 + EDGE_MARGIN, BASE_WIDTH / 2 - EDGE_MARGIN), (-BASE_LENGTH / 2 + EDGE_MARGIN, -BASE_WIDTH / 2 + EDGE_MARGIN), (0, BASE_WIDTH / 2 - EDGE_MARGIN), (0, -BASE_WIDTH / 2 + EDGE_MARGIN), (BASE_LENGTH / 2 - EDGE_MARGIN, 0), (-BASE_LENGTH / 2 + EDGE_MARGIN, 0)]
s3d.hole(base, SCREW_HOLE_DIAMETER, on=hole_positions)