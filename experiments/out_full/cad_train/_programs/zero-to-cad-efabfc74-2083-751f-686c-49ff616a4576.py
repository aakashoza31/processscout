import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 1.0
CHANNEL_LENGTH = 100.0
HOLE_DIAMETER = 3.0
CHAMFER_DISTANCE = 0.5
HOLE_RADIUS = (OUTER_DIAMETER / 2.0) * math.cos(math.pi / 8) * 0.9
OUTER_RADIUS = OUTER_DIAMETER / 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS / math.cos(math.pi / 8)
body = s3d.extrude("body", s3d.polygon(8, OUTER_DIAMETER), CHANNEL_LENGTH)
cavity = s3d.at(s3d.extrude("cavity_tool", s3d.polygon(8, INNER_RADIUS * 2), CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, depth=CHANNEL_LENGTH, on=s3d.ring(8, HOLE_RADIUS))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side")