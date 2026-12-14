import sand3d as s3d
import math

OUTER_HALF_WIDTH = 4.15
INNER_TOP_HALF_WIDTH = 2.65
INNER_BOTTOM_HALF_WIDTH = 3.25
BOTTOM_THICKNESS = 1.0
HEIGHT = 8.0
LENGTH = 10.0
CHAMFER_WIDTH = 0.5

wall_dx = INNER_BOTTOM_HALF_WIDTH - INNER_TOP_HALF_WIDTH
wall_dy = HEIGHT - BOTTOM_THICKNESS
wall_length = math.sqrt(wall_dx**2 + wall_dy**2)
chamfer_dx = CHAMFER_WIDTH * wall_dx / wall_length
chamfer_dy = CHAMFER_WIDTH * wall_dy / wall_length
profile = s3d.poly([
    (-OUTER_HALF_WIDTH, 0),
    (OUTER_HALF_WIDTH, 0),
    (OUTER_HALF_WIDTH, HEIGHT),
    (INNER_TOP_HALF_WIDTH + CHAMFER_WIDTH, HEIGHT),
    (INNER_TOP_HALF_WIDTH - chamfer_dx, HEIGHT - chamfer_dy),
    (INNER_BOTTOM_HALF_WIDTH, BOTTOM_THICKNESS),
    (-INNER_BOTTOM_HALF_WIDTH, BOTTOM_THICKNESS),
    (-INNER_TOP_HALF_WIDTH + chamfer_dx, HEIGHT - chamfer_dy),
    (-INNER_TOP_HALF_WIDTH - CHAMFER_WIDTH, HEIGHT),
    (-OUTER_HALF_WIDTH, HEIGHT),
])
channel = s3d.extrude("U_channel", profile, LENGTH)