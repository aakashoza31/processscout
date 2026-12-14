import sand3d as s3d
import math

OUTER_SIZE = 80.0
WALL_THICKNESS = 1.0
EXTRUDE_DEPTH = 20.0
CENTRAL_GROOVE_WIDTH = 20.0
CENTRAL_GROOVE_DEPTH = 5.0
HOLE_DIAMETER = 5.5
HOLE_CLEARANCE_OFFSET = 12.0
CHAMFER_DISTANCE = 0.5
NOTCH_SIZE = 5.0

half_size = OUTER_SIZE / 2
inner_half_size = half_size - WALL_THICKNESS
inner_notch_diagonal_offset = WALL_THICKNESS * math.sqrt(2) - WALL_THICKNESS

outer = [(-half_size, -half_size), (half_size, -half_size), (half_size, half_size - NOTCH_SIZE), (half_size - NOTCH_SIZE, half_size), (-half_size, half_size)]
inner = [(-inner_half_size, -inner_half_size), (inner_half_size, -inner_half_size), (inner_half_size, half_size - NOTCH_SIZE - WALL_THICKNESS), (half_size - NOTCH_SIZE - WALL_THICKNESS, inner_half_size), (-inner_half_size, inner_half_size)]

body = s3d.extrude("Enclosure", s3d.poly(outer, chamfer=CHAMFER_DISTANCE), EXTRUDE_DEPTH)
cavity = s3d.extrude("Cavity", s3d.poly(inner, chamfer=CHAMFER_DISTANCE), EXTRUDE_DEPTH)
s3d.at(cavity, z=-WALL_THICKNESS)
s3d.cut(body, cavity)

groove = s3d.box("Groove cutter", WALL_THICKNESS + CENTRAL_GROOVE_DEPTH, CENTRAL_GROOVE_WIDTH, EXTRUDE_DEPTH - 2 * WALL_THICKNESS)
s3d.at(groove, x=-half_size + (CENTRAL_GROOVE_DEPTH - WALL_THICKNESS) / 2, y=0, z=WALL_THICKNESS)
s3d.cut(body, groove)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(4, OUTER_SIZE / 2 - HOLE_CLEARANCE_OFFSET, start=0, angle=360))