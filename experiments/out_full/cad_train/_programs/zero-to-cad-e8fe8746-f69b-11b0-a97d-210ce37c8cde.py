import sand3d as s3d

BRACKET_WIDTH = 80.0
LEG_HEIGHT = 60.0
LEG_THICKNESS = 8.0
WEB_THICKNESS = 8.0
DEPTH = 30.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 4.0
HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 2.0

bracket = s3d.extrude("bracket", s3d.poly([(-BRACKET_WIDTH / 2, -15), (BRACKET_WIDTH / 2, -15), (BRACKET_WIDTH / 2, 45), (BRACKET_WIDTH / 2 - WEB_THICKNESS, 45), (BRACKET_WIDTH / 2 - WEB_THICKNESS, -7), (-BRACKET_WIDTH / 2, -7)]), DEPTH)
s3d.chamfer(bracket, CHAMFER_SIZE)
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), DEPTH)
rib = s3d.at(rib, x=BRACKET_WIDTH / 2 - WEB_THICKNESS / 2, y=-15, z=30, rx=90)
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.Frame((BRACKET_WIDTH / 2 - WEB_THICKNESS / 2, -11, 0)))