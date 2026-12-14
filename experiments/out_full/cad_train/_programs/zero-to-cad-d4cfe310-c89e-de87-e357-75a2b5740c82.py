import sand3d as s3d
BODY_DIAMETER = 20.0
TOTAL_HEIGHT = 30.0
HEAD_HEIGHT = 8.0
HEAD_DIAMETER = 18.0
HEX_FLAT = 10.0
HEX_DEPTH = 5.0
CENTRAL_HOLE_DIA = 4.0
SLOT_WIDTH = 5.0
CHAMFER = 0.8
body_height = TOTAL_HEIGHT - HEAD_HEIGHT
body = s3d.cylinder("body", BODY_DIAMETER, body_height)
head = s3d.at(s3d.cylinder("head", HEAD_DIAMETER, HEAD_HEIGHT), z=body_height)
model = s3d.join(body, head)
s3d.hole(model, CENTRAL_HOLE_DIA)
hex_profile = s3d.polygon(6, 2 * HEX_FLAT / (3 ** 0.5))
s3d.pocket(model, hex_profile, depth=HEX_DEPTH, on=model.face("top"))
slot = s3d.at(s3d.box("radial slot", BODY_DIAMETER, SLOT_WIDTH, TOTAL_HEIGHT), x=-BODY_DIAMETER / 2, z=-TOTAL_HEIGHT / 2)
s3d.cut(model, slot)
s3d.chamfer(model, CHAMFER, edges="bottom")