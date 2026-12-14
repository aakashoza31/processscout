import sand3d as s3d

INNER_RADIUS = 38.1
OUTER_RADIUS = 45.43
BODY_START = -12.7
BODY_END = 114.3
CAP_START = 0.0
CAP_DEPTH = 6.35
NOTCH_WIDTH = 6.35
NOTCH_HEIGHT = 6.35
NOTCH_CENTER_OFFSET = 111.125
HOLE_RADIUS = 2.5

BODY_HEIGHT = BODY_END - BODY_START
SIDE_LENGTH = OUTER_RADIUS
body = s3d.extrude("body", s3d.polygon(6, OUTER_RADIUS * 2), BODY_HEIGHT)
inner = s3d.extrude("inner void", s3d.polygon(6, INNER_RADIUS * 2), BODY_HEIGHT + 2)
inner = s3d.at(inner, z=-1)
s3d.cut(body, inner)
cap = s3d.extrude("end cap", s3d.polygon(6, INNER_RADIUS * 2), CAP_DEPTH)
cap = s3d.at(cap, z=CAP_START - BODY_START)
s3d.join(body, cap)

notch_tool = s3d.box("edge relief", SIDE_LENGTH + 2, NOTCH_HEIGHT, NOTCH_WIDTH)
upper_reliefs = s3d.at(s3d.copy(notch_tool), y=OUTER_RADIUS * 3**0.5 / 4 - NOTCH_HEIGHT / 2, z=NOTCH_CENTER_OFFSET - NOTCH_WIDTH / 2, rz=180)
lower_reliefs = s3d.at(s3d.copy(notch_tool), y=-OUTER_RADIUS * 3**0.5 / 4 + NOTCH_HEIGHT / 2, z=BODY_HEIGHT - NOTCH_CENTER_OFFSET - NOTCH_WIDTH / 2)
s3d.cut(body, upper_reliefs, lower_reliefs)
s3d.delete(notch_tool)
