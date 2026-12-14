import sand3d as s3d
OUTER_RADIUS = 9.525
BODY_DEPTH = 25.4
CHAMFER_WIDTH = 1.27
FRONT_RADIUS = OUTER_RADIUS - CHAMFER_WIDTH
BORE_RADIUS = 4.7625
SQUARE_HALF_WIDTH = 4.7625
SQUARE_DEPTH = 11.0998
HEX_DEPTH = 9.525
HEX_CIRCUMRADIUS = 7.3425
body = s3d.revolve("body", [(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, BODY_DEPTH - CHAMFER_WIDTH), (FRONT_RADIUS, BODY_DEPTH), (0, BODY_DEPTH)])
s3d.hole(body, 2 * BORE_RADIUS)
square_tool = s3d.at(s3d.box("square counterbore", 2 * SQUARE_HALF_WIDTH, 2 * SQUARE_HALF_WIDTH, SQUARE_DEPTH + 1), z=BODY_DEPTH - SQUARE_DEPTH)
s3d.cut(body, square_tool)
hex_tool = s3d.extrude("hex recess", s3d.polygon(6, 2 * HEX_CIRCUMRADIUS), HEX_DEPTH)
hex_tool = s3d.at(hex_tool, rz=6, z=0)
s3d.cut(body, hex_tool)