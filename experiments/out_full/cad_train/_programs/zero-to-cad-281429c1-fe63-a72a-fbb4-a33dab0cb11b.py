import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 30.0
BRACKET_THICKNESS = 8.0
RECESS_WIDTH = 60.0
RECESS_DEPTH = 4.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_MARGIN_EDGE = 5.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
CHAMFER_SIZE = 0.8

bracket = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, BRACKET_THICKNESS), x=RECESS_WIDTH / 2 + RIB_THICKNESS / 2)
other_rib = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(bracket, rib, other_rib)
s3d.pocket(bracket, s3d.rect(RECESS_WIDTH, BRACKET_HEIGHT), depth=RECESS_DEPTH, on=bracket.face("top"))
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING, BRACKET_HEIGHT - 2 * HOLE_MARGIN_EDGE))
s3d.chamfer(bracket, CHAMFER_SIZE, edges="side")