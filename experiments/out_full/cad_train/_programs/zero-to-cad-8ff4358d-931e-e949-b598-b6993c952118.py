import sand3d as s3d

ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
ARM_LENGTH = 80.0
POCKET_WIDTH = 5.0
POCKET_HEIGHT = 8.0
POCKET_CIRCLE_RADIUS = 2.0
POCKET_DEPTH = 5.0
BOOLEAN_OVERLAP = 0.01

body = s3d.box("Part", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH)
pocket_tool = s3d.extrude("pocket cutter", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), POCKET_DEPTH + BOOLEAN_OVERLAP)
pocket_tool = s3d.at(pocket_tool, y=ARM_THICKNESS / 2 - POCKET_DEPTH, z=ARM_LENGTH / 2 - POCKET_HEIGHT / 2)
circle_tool = s3d.at(s3d.cylinder("pocket island", 2 * POCKET_CIRCLE_RADIUS, POCKET_DEPTH + 2 * BOOLEAN_OVERLAP), y=ARM_THICKNESS / 2 - POCKET_DEPTH / 2, z=ARM_LENGTH / 2, rx=90)
s3d.cut(pocket_tool, circle_tool)
s3d.cut(body, pocket_tool)