import sand3d as s3d

CAP_OUTER_DIA = 50.0
CAP_HEIGHT = 12.0
WALL_THICKNESS = 4.0
KEY_WIDTH = 8.0
KEY_DEPTH = 2.0
KEY_LENGTH = 30.0
SMALL_FILLET = 1.0
BOSS_HEIGHT_FACTOR = 0.25
HEX_DIA = 12.0
HEX_DEPTH = 3.0
OUTER_GROOVE_DEPTH = 1.5
OUTER_GROOVE_WIDTH = 4.0

cap = s3d.cylinder("cap body", CAP_OUTER_DIA, CAP_HEIGHT)
s3d.cut(cap, s3d.at(s3d.cylinder("interior cutter", CAP_OUTER_DIA - 2 * WALL_THICKNESS, CAP_HEIGHT + WALL_THICKNESS), z=CAP_HEIGHT * BOSS_HEIGHT_FACTOR))
hex_tool = s3d.at(s3d.extrude("hex socket tool", s3d.polygon(6, HEX_DIA), HEX_DEPTH + WALL_THICKNESS), x=CAP_OUTER_DIA / 2 - WALL_THICKNESS / 2 - HEX_DEPTH - WALL_THICKNESS, z=CAP_HEIGHT / 2, ry=90)
s3d.cut(cap, hex_tool)
groove = s3d.at(s3d.box("underside groove", CAP_OUTER_DIA + WALL_THICKNESS, OUTER_GROOVE_WIDTH, OUTER_GROOVE_DEPTH))
s3d.cut(cap, groove)
s3d.soften(cap, SMALL_FILLET, angle=30)