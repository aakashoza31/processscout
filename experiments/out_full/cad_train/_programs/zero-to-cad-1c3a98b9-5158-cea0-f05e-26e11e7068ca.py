import sand3d as s3d
import math

WIDTH = 80.0
HEIGHT = 60.0
PLATE_THICKNESS = 6.0
DIAGONAL_WIDTH = 10.0
DEPTH = 10.0
WALL_THICKNESS = 2.0
CHAMFER = 1.0
HOLE_DIA = 5.0
HOLE_OFFSET_X = 20.0

diagonal_length = math.hypot(WIDTH, HEIGHT - 2 * PLATE_THICKNESS)
diagonal_angle = math.degrees(math.atan2(HEIGHT - 2 * PLATE_THICKNESS, WIDTH))
inner_width = WIDTH - 2 * WALL_THICKNESS
inner_plate_thickness = PLATE_THICKNESS - 2 * WALL_THICKNESS
inner_diagonal_width = DIAGONAL_WIDTH - 2 * WALL_THICKNESS
inner_diagonal_length = diagonal_length - 2 * WALL_THICKNESS
inner_depth = DEPTH - 2 * WALL_THICKNESS
top_y = HEIGHT / 2 - PLATE_THICKNESS / 2
bottom_y = -top_y

brace = s3d.at(s3d.box("top plate", WIDTH, PLATE_THICKNESS, DEPTH), y=top_y)
lower = s3d.at(s3d.box("bottom plate", WIDTH, PLATE_THICKNESS, DEPTH), y=bottom_y)
diagonal = s3d.at(s3d.box("diagonal", DIAGONAL_WIDTH, diagonal_length, DEPTH), rz=diagonal_angle)
s3d.join(brace, lower, diagonal)
s3d.chamfer(brace, CHAMFER)

inner = s3d.at(s3d.box("inner top", inner_width, inner_plate_thickness, inner_depth), y=top_y, z=WALL_THICKNESS)
inner_lower = s3d.at(s3d.box("inner bottom", inner_width, inner_plate_thickness, inner_depth), y=bottom_y, z=WALL_THICKNESS)
inner_diag = s3d.at(s3d.box("inner diagonal", inner_diagonal_width, inner_diagonal_length, inner_depth), rz=diagonal_angle, z=WALL_THICKNESS)
s3d.join(inner, inner_lower, inner_diag)
s3d.cut(brace, inner)
s3d.hole(brace, HOLE_DIA, on=[(-HOLE_OFFSET_X, top_y, DEPTH / 2), (HOLE_OFFSET_X, top_y, DEPTH / 2)])