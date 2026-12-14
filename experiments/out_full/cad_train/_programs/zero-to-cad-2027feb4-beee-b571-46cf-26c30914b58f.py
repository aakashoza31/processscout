import sand3d as s3d

PULLEY_OUTER_DIA = 80.0
PULLEY_INNER_DIA = 30.0
PULLEY_WIDTH = 20.0
BELT_GROOVE_DEPTH = 5.0
BELT_GROOVE_WIDTH = 12.0
KEY_SLOT_WIDTH = 10.0
KEY_SLOT_DEPTH = 5.0
KEY_SLOT_LENGTH = 35.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_HEAD_DIAMETER = 8.0
SET_SCREW_HEAD_DEPTH = 3.0
FILLET_RADIUS = 2.5

body = s3d.cylinder("Pulley", PULLEY_OUTER_DIA, PULLEY_WIDTH)
s3d.hole(body, PULLEY_INNER_DIA)
s3d.fillet(body, FILLET_RADIUS, edges="all")
groove_tool = s3d.at(s3d.cylinder("Belt groove cutter", PULLEY_OUTER_DIA - 2 * BELT_GROOVE_DEPTH, BELT_GROOVE_WIDTH), z=(PULLEY_WIDTH - BELT_GROOVE_WIDTH) / 2)
s3d.cut(body, groove_tool)
key_tool = s3d.at(s3d.box("Key slot cutter", KEY_SLOT_LENGTH, PULLEY_WIDTH, KEY_SLOT_DEPTH), y=PULLEY_OUTER_DIA / 2 - KEY_SLOT_DEPTH / 2, z=(PULLEY_WIDTH - KEY_SLOT_DEPTH) / 2)
s3d.cut(body, key_tool)
screw = s3d.at(s3d.cylinder("Set screw cutter", SET_SCREW_DIAMETER, PULLEY_WIDTH), x=PULLEY_INNER_DIA / 4 + PULLEY_WIDTH / 2, z=PULLEY_WIDTH / 2, ry=90)
s3d.cut(body, screw)