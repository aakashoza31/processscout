import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_HEIGHT = 40.0
BRACKET_THICKNESS = 5.0
CANTILEVER_LENGTH = 50.0
CANTILEVER_WIDTH = 20.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 8.0
RIB_SPACING = 6.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET_X = BRACKET_LENGTH / 4.0
HOLE_OFFSET_Y = BRACKET_HEIGHT / 2.0
CHAMFER_DIST = 0.8

half_length = (BRACKET_LENGTH + CANTILEVER_LENGTH) / 2.0
elbow_x = half_length - CANTILEVER_LENGTH
bracket = s3d.extrude("bracket", s3d.poly([(-half_length, -BRACKET_HEIGHT / 2.0), (-half_length, BRACKET_HEIGHT / 2.0), (elbow_x, BRACKET_HEIGHT / 2.0), (elbow_x, 0.0), (half_length, 0.0), (half_length, -BRACKET_HEIGHT / 2.0)]), BRACKET_THICKNESS)
s3d.chamfer(bracket, CHAMFER_DIST, edges="side", angle=60)
s3d.hole(bracket, HOLE_DIAMETER, on=(-half_length + HOLE_OFFSET_X, -BRACKET_HEIGHT / 2.0 + HOLE_OFFSET_Y))
rib_tool = s3d.extrude("rib_cut", s3d.rect(RIB_WIDTH, RIB_HEIGHT), BRACKET_THICKNESS + CHAMFER_DIST)
rib_frames = [s3d.Frame((18, -10, -CHAMFER_DIST)), s3d.Frame((24, -10, -CHAMFER_DIST)), s3d.Frame((30, -10, -CHAMFER_DIST)), s3d.Frame((36, -10, -CHAMFER_DIST)), s3d.Frame((42, -10, -CHAMFER_DIST)), s3d.Frame((48, -10, -CHAMFER_DIST))]
s3d.cut(bracket, s3d.at(rib_tool, on=rib_frames))