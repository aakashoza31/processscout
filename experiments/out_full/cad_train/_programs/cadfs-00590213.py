import sand3d as s3d

OUTER_WIDTH = 26.0
OUTER_HEIGHT = 11.2
CORNER_RADIUS = 3.0
THICKNESS = 1.0
SLOT_LENGTH = 21.0
SLOT_WIDTH = 2.6
SLOT_INNER_Y = 0.5
SLOT_OUTER_Y = 3.1
CHAMFER_WIDTH = 1.0

body = s3d.extrude("body", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.chamfer(body, CHAMFER_WIDTH, edges="top bottom", angle=30)
s3d.cut(body,
    s3d.at(s3d.box("slot_tool", SLOT_LENGTH, SLOT_WIDTH, THICKNESS + 0.4), y=(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=-0.2),
    s3d.at(s3d.box("slot_tool", SLOT_LENGTH, SLOT_WIDTH, THICKNESS + 0.4), y=-(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=-0.2))