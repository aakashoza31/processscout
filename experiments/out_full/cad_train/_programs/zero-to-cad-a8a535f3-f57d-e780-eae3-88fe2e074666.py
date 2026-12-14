import sand3d as s3d

LENGTH = 80.0
OUTER_WIDTH = 40.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
TONGUE_LENGTH = 30.0
TONGUE_HEIGHT = 5.0
TONGUE_DEPTH = 2.0
HOLE_X_OFFSET = 0.0
HOLE_Y_OFFSET = 5.0
HOLE_DIAMETER = 4.0
HOLE_CBORE_DIAMETER = 6.5
HOLE_CBORE_DEPTH = 3.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 10.0

result = s3d.at(s3d.box("result", LENGTH, OUTER_WIDTH, OUTER_HEIGHT), z=0)
inner = s3d.at(s3d.box("inner", LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT), z=-WALL_THICKNESS / 2)
result = s3d.cut(result, inner)
tongue = s3d.at(s3d.box("tongue", TONGUE_LENGTH, TONGUE_DEPTH, TONGUE_HEIGHT), y=OUTER_WIDTH / 2 + TONGUE_DEPTH / 2, z=0)
result = s3d.join(result, tongue)
s3d.hole(result, HOLE_DIAMETER, on=(HOLE_X_OFFSET, HOLE_Y_OFFSET), cbore=(HOLE_CBORE_DIAMETER, HOLE_CBORE_DEPTH))
rib_cut_depth = OUTER_HEIGHT - WALL_THICKNESS
rib_frames = s3d.grid(7, 1, RIB_SPACING).move(y=-OUTER_WIDTH / 2 + rib_cut_depth / 2)
rib_tool = s3d.at(s3d.box("rib relief", RIB_WIDTH, rib_cut_depth, RIB_HEIGHT), z=OUTER_HEIGHT / 2 - RIB_HEIGHT / 2)
result = s3d.cut(result, s3d.at(rib_tool, on=rib_frames))
s3d.chamfer(result, CHAMFER_SIZE, edges="side", angle=10)