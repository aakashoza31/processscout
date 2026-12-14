import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
TUBE_LENGTH = 70.0
WALL_THICKNESS = 5.0
RHOMBUS_DIAG = 25.0
CHAMFER_SIZE = 1.0
CLEARANCE = 0.2

inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
pocket_depth = WALL_THICKNESS + CLEARANCE

outer = s3d.box("Tube", OUTER_WIDTH, OUTER_HEIGHT, TUBE_LENGTH)
inner = s3d.at(s3d.box("Interior", inner_width, inner_height, TUBE_LENGTH + 2 * CLEARANCE), z=-CLEARANCE)
s3d.cut(outer, inner)
pocket = s3d.extrude("Pocket", s3d.polygon(4, RHOMBUS_DIAG), pocket_depth + CLEARANCE)
pocket = s3d.at(pocket, x=OUTER_WIDTH / 2 - pocket_depth, z=TUBE_LENGTH / 2, ry=90)
s3d.cut(outer, pocket)
s3d.chamfer(outer, CHAMFER_SIZE, edges="side")