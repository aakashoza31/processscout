import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 40.0
BRACKET_THICKNESS = 8.0
ROLL_RADIUS = 2.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_SPACING = 10.0
HEX_CLEARANCE_DIA = 8.0
CHAMFER_DIST = 0.5

bracket = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS)
s3d.fillet(bracket, ROLL_RADIUS, edges="top")
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING).move(x=-RIB_SPACING / 2), z=BRACKET_THICKNESS)
s3d.join(bracket, ribs)
s3d.hole(bracket, HEX_CLEARANCE_DIA, depth=BRACKET_THICKNESS + RIB_HEIGHT)
cutter = s3d.extrude("hex cutter", s3d.polygon(6, 2 * HEX_CLEARANCE_DIA / (3 ** 0.5)), BRACKET_THICKNESS + RIB_HEIGHT + 2)
cutter = s3d.at(cutter, z=-1)
s3d.cut(bracket, cutter)
s3d.chamfer(bracket, CHAMFER_DIST, edges="bottom")