import sand3d as s3d

BRACKET_WIDTH = 70.0
BRACKET_HEIGHT = 40.0
BRACKET_THICKNESS = 10.0
NOTCH_WIDTH = 20.0
NOTCH_DEPTH = 8.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 22.0
RIB_OFFSET_X = 0.0
RIB_PROTRUSION = 6.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 0.0
HOLE_OFFSET_Y = 0.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

bracket = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS)
# The side notch opens through the rear edge and spans the full thickness.
notch = s3d.at(s3d.box("Notch cutter", NOTCH_DEPTH, NOTCH_DEPTH, NOTCH_WIDTH), y=BRACKET_HEIGHT / 2 - NOTCH_DEPTH / 2, z=BRACKET_THICKNESS / 2 - NOTCH_WIDTH / 2)
s3d.cut(bracket, notch)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_PROTRUSION), x=RIB_OFFSET_X, z=-RIB_PROTRUSION)
s3d.join(bracket, rib)
s3d.hole(bracket, HOLE_DIAMETER, on=(HOLE_OFFSET_X, HOLE_OFFSET_Y))
s3d.fillet(bracket, FILLET_RADIUS, edges="side")
s3d.chamfer(bracket, CHAMFER_DISTANCE, edges="top")