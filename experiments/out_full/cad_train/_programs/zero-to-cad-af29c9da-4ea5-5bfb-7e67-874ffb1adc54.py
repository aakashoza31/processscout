import sand3d as s3d

BRACKET_WIDTH = 70.0
BRACKET_DEPTH = 30.0
BRACKET_THICKNESS = 5.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_OVERLAP = 2.0
CLEARANCE_DIA = 4.0
CLEARANCE_OFFSET_X = 0.0
CLEARANCE_OFFSET_Y = 0.0
EDGE_CHAMFER = 0.8
RIB_NOTCH_WIDTH = 2.0
RIB_NOTCH_DEPTH = 4.0
NOTCH_OVERLAP = 1.0

rib_pos_y = BRACKET_DEPTH / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP
notch_pos_y = BRACKET_DEPTH / 2 + RIB_NOTCH_DEPTH / 2 - NOTCH_OVERLAP
cutter_depth = BRACKET_THICKNESS + 2 * EDGE_CHAMFER

bracket = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_DEPTH, BRACKET_THICKNESS)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, BRACKET_THICKNESS), y=rib_pos_y)
rib_pair = [ribs, s3d.transform(s3d.copy(ribs), mirror="y")]
s3d.join(bracket, rib_pair)
notch = s3d.at(s3d.box("Rib notch", RIB_NOTCH_WIDTH, RIB_NOTCH_DEPTH, cutter_depth), y=notch_pos_y, z=(BRACKET_THICKNESS-cutter_depth)/2)
s3d.cut(bracket, notch, s3d.transform(s3d.copy(notch), mirror="y"))
s3d.hole(bracket, CLEARANCE_DIA, on=(CLEARANCE_OFFSET_X, CLEARANCE_OFFSET_Y))
s3d.chamfer(bracket, EDGE_CHAMFER, angle=45)