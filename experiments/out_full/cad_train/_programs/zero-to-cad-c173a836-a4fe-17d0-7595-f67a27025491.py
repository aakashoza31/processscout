import sand3d as s3d
import math
OUTER_RADIUS = 30.0
TUBE_LENGTH = 80.0
WALL_THICKNESS = 3.0
HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 1.0
MID_Z = 0.0
SIDE_COUNT = 5
OUTER_VERTEX_RADIUS = OUTER_RADIUS / 2
APOTHEM = OUTER_VERTEX_RADIUS * math.cos(math.pi / SIDE_COUNT)
INNER_VERTEX_RADIUS = (APOTHEM - WALL_THICKNESS) / math.cos(math.pi / SIDE_COUNT)
CHAMFER_RADIAL_OFFSET = CHAMFER_SIZE / math.cos(math.pi / SIDE_COUNT)
outer = s3d.extrude("outer", s3d.polygon(SIDE_COUNT, 2 * OUTER_VERTEX_RADIUS), TUBE_LENGTH)
inner = s3d.extrude("inner", s3d.polygon(SIDE_COUNT, 2 * INNER_VERTEX_RADIUS), TUBE_LENGTH)
tube = s3d.cut(outer, inner)
s3d.chamfer(tube, CHAMFER_SIZE, edges="top bottom")