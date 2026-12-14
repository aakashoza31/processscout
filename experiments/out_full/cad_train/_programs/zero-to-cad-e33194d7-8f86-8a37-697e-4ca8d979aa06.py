import sand3d as s3d
import math

BODY_WIDTH = 70.0
BODY_DEPTH = 30.0
BODY_HEIGHT = 50.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 20.0
KEY_FLAT = 15.0
KEY_HEIGHT = 12.0
CHAMFER = 2.0
OVERLAP = 0.5

HEX_RADIUS = KEY_FLAT / math.sqrt(3)
HEX_CENTER_X = BODY_WIDTH / 2 - (HEX_RADIUS - OVERLAP)
HEX_BOTTOM = BODY_HEIGHT / 2 - KEY_HEIGHT / 2

body = s3d.extrude("SocketBody", s3d.poly([
    (-BODY_WIDTH / 2, -BODY_DEPTH / 2),
    (BODY_WIDTH / 2, -BODY_DEPTH / 2),
    (BODY_WIDTH / 2, BODY_DEPTH / 2 - CHAMFER),
    (BODY_WIDTH / 2 - CHAMFER, BODY_DEPTH / 2),
    (-BODY_WIDTH / 2 + CHAMFER, BODY_DEPTH / 2),
    (-BODY_WIDTH / 2, BODY_DEPTH / 2 - CHAMFER),
]), BODY_HEIGHT)
s3d.hole(body, POCKET_DIAMETER, depth=POCKET_DEPTH, on=body.face("top"))
key = s3d.at(s3d.extrude("HexKey", s3d.polygon(6, 2 * HEX_RADIUS), KEY_HEIGHT), x=HEX_CENTER_X, z=HEX_BOTTOM)
s3d.join(body, key)