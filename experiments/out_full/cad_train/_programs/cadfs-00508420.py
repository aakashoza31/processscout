import sand3d as s3d
import math

OUTER_RADIUS = 15.0
BODY_HEIGHT = 50.0
HEX_APOTHEM = 2.625
HEX_RADIUS = 2.0 * HEX_APOTHEM / math.sqrt(3.0)
POCKET_DEPTH = 25.0

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_HEIGHT)
hex_profile = s3d.polygon(6, 2 * HEX_RADIUS)
pocket_tool = s3d.at(s3d.extrude("HexPocketTool", hex_profile, POCKET_DEPTH), z=BODY_HEIGHT - POCKET_DEPTH)
s3d.cut(body, pocket_tool)