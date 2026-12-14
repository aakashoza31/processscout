import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 60.0
BRACKET_THICKNESS = 8.0
FLANGE_LENGTH = 30.0
GUSSET_THICKNESS = 5.0
GUSSET_HEIGHT = 40.0
HOLE_DIAMETER = 10.0
HOLE_CLEARANCE = HOLE_DIAMETER + 2.0
CBORE_DIAMETER = 14.0
CBORE_DEPTH = 2.0
FILLET_RADIUS = 3.0

plate = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_THICKNESS, BRACKET_HEIGHT)
s3d.at(plate, y=-12.5, z=10)
flange = s3d.box("Flange", BRACKET_WIDTH, FLANGE_LENGTH, BRACKET_THICKNESS)
s3d.at(flange, y=6.5, z=36)
s3d.fillet(flange, FILLET_RADIUS, edges="side")
s3d.join(plate, flange)
gusset = s3d.extrude("Gusset", s3d.poly([(-30, -40), (10, -40), (10, 40)]), GUSSET_THICKNESS, on=s3d.Frame((0, -21.5, 40), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.join(plate, gusset)
s3d.hole(plate, HOLE_CLEARANCE, on=(20, -12.5), cbore=(CBORE_DIAMETER, CBORE_DEPTH))