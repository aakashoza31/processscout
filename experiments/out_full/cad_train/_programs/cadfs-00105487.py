import sand3d as s3d

SHAFT_RADIUS = 2.5
SHAFT_LENGTH = 40.0
FIRST_HEAD_RADIUS = 3.0
FIRST_HEAD_HEIGHT = 4.0
SECOND_HEAD_RADIUS = 3.5
SECOND_HEAD_HEIGHT = 4.0
HEX_SIDES = 6
HEX_ROTATION = 30

part = s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH)
first_head = s3d.at(s3d.extrude("first head", s3d.polygon(HEX_SIDES, FIRST_HEAD_RADIUS * 2), FIRST_HEAD_HEIGHT), z=SHAFT_LENGTH)
second_head = s3d.at(s3d.extrude("second head", s3d.polygon(HEX_SIDES, SECOND_HEAD_RADIUS * 2), SECOND_HEAD_HEIGHT), z=SHAFT_LENGTH + FIRST_HEAD_HEIGHT)
first_head = s3d.at(first_head, rz=HEX_ROTATION)
second_head = s3d.at(second_head, rz=HEX_ROTATION)
s3d.join(part, first_head, second_head)