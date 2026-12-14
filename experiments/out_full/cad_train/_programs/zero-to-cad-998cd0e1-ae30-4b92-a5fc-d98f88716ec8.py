import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_HEIGHT = 60.0
LEG1_WIDTH = 30.0
LEG2_WIDTH = 30.0
LEG2_HEIGHT = 20.0
THICKNESS = 8.0
CORNER_FILLET_RADIUS = 5.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
BLIND_HOLE_DEPTH = 6.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 4.0
POCKET_DEPTH = 4.0
POCKET_WIDTH = 15.0
POCKET_LENGTH = 30.0

bracket = s3d.extrude("Bracket", s3d.poly([(-30, -30), (0, -30), (0, -10), (30, -10), (30, 30), (-30, 30)]), THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, THICKNESS), x=0, y=-10)
s3d.join(bracket, rib)
s3d.chamfer(bracket, CHAMFER_DISTANCE, edges="side")
s3d.fillet(bracket, CORNER_FILLET_RADIUS, edges="top")
s3d.pocket(bracket, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=THICKNESS, on=s3d.Frame((-7.5, -15, THICKNESS)))
s3d.hole(bracket, HOLE_DIAMETER, on=[(-25, -5), (-5, -5), (5, -20), (15, -20)])