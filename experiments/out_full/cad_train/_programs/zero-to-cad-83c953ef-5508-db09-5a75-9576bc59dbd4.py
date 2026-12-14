import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
CLAMP_LENGTH = 60
RIB_WIDTH = 8
RIB_DEPTH = 4
RIB_SPACING = 12
POCKET_DIAMETER = 20
POCKET_DEPTH = 15
CHAMFER_DISTANCE = 1

outer = s3d.cylinder("outer_body", OUTER_DIAMETER, CLAMP_LENGTH)
s3d.hole(outer, OUTER_DIAMETER - 2 * WALL_THICKNESS, depth=CLAMP_LENGTH - WALL_THICKNESS, on=outer.face("bottom"))
cutaway = s3d.at(s3d.box("half_cut", CLAMP_LENGTH * 1.2, OUTER_DIAMETER, OUTER_DIAMETER), y=OUTER_DIAMETER / 2, z=-OUTER_DIAMETER / 2)
s3d.cut(outer, cutaway)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)
pocket_length = POCKET_DEPTH + WALL_THICKNESS
pocket_tool = s3d.at(s3d.cylinder("pocket_cutter", POCKET_DIAMETER, pocket_length), y=-OUTER_DIAMETER / 2 - WALL_THICKNESS, z=CLAMP_LENGTH / 2 - POCKET_DEPTH / 2, rx=-90)
s3d.cut(outer, pocket_tool)