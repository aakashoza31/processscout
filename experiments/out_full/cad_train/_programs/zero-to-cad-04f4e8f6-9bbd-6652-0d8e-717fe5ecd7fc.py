import sand3d as s3d

LEG1_LENGTH = 70.0
LEG2_LENGTH = 50.0
THICKNESS = 8.0
WALL_THICKNESS = 2.0
CHAMFER_DISTANCE = 0.8
SPOTFACE_DIAMETER = 4.0
SPOTFACE_DEPTH = 2.0
SPOTFACE_ROWS = 2
SPOTFACE_COLS = 3
SPOTFACE_SPACING_X = 12.0
SPOTFACE_SPACING_Y = 12.0

outer_width = LEG1_LENGTH + THICKNESS
outer_height = LEG2_LENGTH + THICKNESS
bracket = s3d.extrude("Bracket", s3d.poly([(-outer_width / 2, -outer_height / 2), (outer_width / 2, -outer_height / 2), (outer_width / 2, outer_height / 2 - CHAMFER_DISTANCE), (outer_width / 2 - CHAMFER_DISTANCE, outer_height / 2), (-outer_width / 2, outer_height / 2)]), THICKNESS)
s3d.cut(bracket, s3d.at(s3d.box("opening", LEG1_LENGTH, LEG2_LENGTH, THICKNESS * 2), x=WALL_THICKNESS, y=WALL_THICKNESS, z=-THICKNESS / 2))