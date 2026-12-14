import sand3d as s3d

OUTER_RADIUS = 19.05
BODY_LENGTH = 50.8
SQUARE_HALF_WIDTH = 4.7625
ROUND_BORE_RADIUS = 4.7625
FRONT_POCKET_DEPTH = 11.0998
HEX_RADIUS = 7.3025
HEX_POCKET_DEPTH = 9.525

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_LENGTH)
s3d.hole(body, 2 * ROUND_BORE_RADIUS)
s3d.pocket(body, s3d.rect(2 * SQUARE_HALF_WIDTH, 2 * SQUARE_HALF_WIDTH), depth=FRONT_POCKET_DEPTH)
hex_tool = s3d.extrude("hex pocket tool", s3d.polygon(6, 2 * HEX_RADIUS), HEX_POCKET_DEPTH)
s3d.at(hex_tool, z=BODY_LENGTH - HEX_POCKET_DEPTH, rz=210)
s3d.cut(body, hex_tool)