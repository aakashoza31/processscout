import sand3d as s3d

OUTER_WIDTH = 80
OUTER_DEPTH = 60
OUTER_HEIGHT = 20
CAVITY_WIDTH = 70
CAVITY_DEPTH = 50
CAVITY_HEIGHT = 12
SLOT_WIDTH = 10
SLOT_LENGTH = 30
HEX_DIAMETER = 15
HEX_DEPTH = 8
HEX_OFFSET_Y = 12
HOLE_DIAMETER = 8
MOUNT_OFFSET_X = 28
RIB_WIDTH = 5
RIB_LENGTH = 35
RIB_HEIGHT = 3
RIB_SPACING = 45
RIB_OFFSET_Y = 20
CHAMFER = 1.5

body = s3d.box("Mount socket", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
s3d.chamfer(body, CHAMFER, angle=45)
s3d.pocket(body, s3d.rect(CAVITY_WIDTH, CAVITY_DEPTH), depth=CAVITY_HEIGHT, on=body.face("bottom"))
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), CAVITY_HEIGHT)
slot = s3d.at(slot, x=CAVITY_WIDTH / 2, y=CAVITY_DEPTH / 2, z=0)
s3d.cut(body, slot)
hex_tool = s3d.extrude("hex pocket cutter", s3d.polygon(6, HEX_DIAMETER), HEX_DEPTH)
hex_tool = s3d.at(hex_tool, y=-OUTER_DEPTH / 2 + HEX_OFFSET_Y, rz=30)
s3d.cut(body, hex_tool)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * MOUNT_OFFSET_X, on=body.face("top")))
ribs = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT)
ribs = s3d.at(ribs, x=RIB_SPACING / 2, y=RIB_OFFSET_Y, z=OUTER_HEIGHT - RIB_HEIGHT)
rib2 = s3d.at(s3d.copy(ribs), x=-RIB_SPACING / 2)
s3d.join(body, ribs, rib2)