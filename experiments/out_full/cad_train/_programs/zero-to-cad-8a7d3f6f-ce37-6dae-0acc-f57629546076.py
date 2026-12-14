import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
CHAMFER_DISTANCE = 1.0
ARC_HEIGHT = 12.0

outline = s3d.poly([(-BLOCK_LENGTH / 2, -BLOCK_WIDTH / 2), (BLOCK_LENGTH / 2, -BLOCK_WIDTH / 2), (BLOCK_LENGTH / 2, -ARC_HEIGHT / 2), s3d.arc(center=(BLOCK_LENGTH / 2, 0), r=ARC_HEIGHT / 2, start=-90, end=90), (BLOCK_LENGTH / 2, BLOCK_WIDTH / 2), (-BLOCK_LENGTH / 2, BLOCK_WIDTH / 2)])
body = s3d.extrude("Body", outline, BLOCK_HEIGHT)
cavity = s3d.extrude("Cavity", s3d.offset(outline, -WALL_THICKNESS), BLOCK_HEIGHT - 2 * WALL_THICKNESS, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side")
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y))