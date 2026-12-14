import sand3d as s3d
BODY_DIAMETER = 60.0
BODY_LENGTH = 80.0
WALL_THICKNESS = 5.0
INLET_DIAMETER = 20.0
POCKET_WIDTH = 18.0
POCKET_LENGTH = 30.0
POCKET_DEPTH = 6.0
CHAMFER_DISTANCE = 2.0
BOLT_HOLE_DIA = 5.0
BOLT_HOLE_SPACING = 40.0
STEM_DIAMETER = 12.0
STEM_LENGTH = 20.0

body = s3d.cylinder("Body", BODY_DIAMETER, BODY_LENGTH)
bore = s3d.at(s3d.cylinder("Inner bore", BODY_DIAMETER - 2 * WALL_THICKNESS, BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, bore)
stem = s3d.at(s3d.cylinder("Stem", STEM_DIAMETER, STEM_LENGTH), z=(BODY_LENGTH - STEM_LENGTH) / 2)
s3d.join(body, stem)
inlet_tool = s3d.cylinder("Inlet cutter", INLET_DIAMETER, WALL_THICKNESS + 2)
s3d.chamfer(inlet_tool, CHAMFER_DISTANCE, edges="top bottom")
s3d.cut(body, s3d.at(inlet_tool, x=BODY_DIAMETER / 2 - WALL_THICKNESS / 2 - (WALL_THICKNESS + 2) / 2, z=BODY_LENGTH / 2, ry=90))
pocket_tool = s3d.at(s3d.box("Pocket cutter", POCKET_DEPTH, POCKET_WIDTH, POCKET_LENGTH), x=BODY_DIAMETER / 2 - WALL_THICKNESS - POCKET_DEPTH / 2, z=(BODY_LENGTH - POCKET_LENGTH) / 2)
s3d.cut(body, pocket_tool)
s3d.hole(body, BOLT_HOLE_DIA, on=s3d.grid(2, 1, BOLT_HOLE_SPACING).move(z=BODY_LENGTH))