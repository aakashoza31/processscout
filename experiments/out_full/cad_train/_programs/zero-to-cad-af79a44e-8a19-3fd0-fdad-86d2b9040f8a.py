import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 40.0
HEIGHT = 30.0
WALL_THICKNESS = 3.0
INNER_LENGTH = OUTER_LENGTH - 2 * WALL_THICKNESS
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

outer = s3d.box("outer", OUTER_LENGTH, OUTER_WIDTH, HEIGHT)
inner = s3d.box("inner", INNER_LENGTH, INNER_WIDTH, HEIGHT)
inner = s3d.fillet(inner, FILLET_RADIUS, edges="bottom")
inner = s3d.chamfer(inner, CHAMFER_DISTANCE, edges="side")
outer = s3d.cut(outer, inner)
