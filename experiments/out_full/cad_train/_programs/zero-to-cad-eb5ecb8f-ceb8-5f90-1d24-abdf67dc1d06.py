import sand3d as s3d
BACK_WIDTH = 80
BACK_HEIGHT = 50
FRONT_WIDTH = 85
FRONT_HEIGHT = 45
THICKNESS = 10
FRONT_ANGLE = 5
EDGE_CHAMFER = 0.5
EYE_DIAMETER = 12
SLOT_CENTER_X = 30
SLOT_WIDTH = 6
SLOT_HEIGHT = 20
RIB_OFFSET = 20
RIB_WIDTH = 8
RIB_HEIGHT = 3
bottom = s3d.rect(BACK_WIDTH, BACK_HEIGHT)
top = s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), z=THICKNESS, rx=FRONT_ANGLE)
body = s3d.loft("ClevisBody", bottom, top)
s3d.hole(body, EYE_DIAMETER, on=s3d.Frame((0, 0, THICKNESS)))
slot = s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), THICKNESS * 2)
s3d.cut(body, s3d.at(slot, x=SLOT_CENTER_X, z=-THICKNESS / 2))
rib = s3d.extrude("Rib", s3d.polygon(3, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 2, RIB_OFFSET * 2, RIB_OFFSET * 2), z=-RIB_HEIGHT)
s3d.join(body, ribs)
s3d.chamfer(body, EDGE_CHAMFER)