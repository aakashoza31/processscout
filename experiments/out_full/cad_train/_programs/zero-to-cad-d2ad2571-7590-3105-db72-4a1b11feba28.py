import sand3d as s3d
import math

ARC_RADIUS = 30.0
PROFILE_SIDE = 10.0
BLOCK_HEIGHT = 15.0
OUTER_FILLET = 2.0
TOP_FILLET = 1.5
WALL_CHAMFER = 1.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 8.0

INNER_RADIUS = ARC_RADIUS - PROFILE_SIDE / 2
OUTER_RADIUS = ARC_RADIUS + PROFILE_SIDE / 2

outline = s3d.poly([
    s3d.arc(center=(0, -OUTER_RADIUS / 2), r=OUTER_RADIUS, start=0, end=180),
    (-INNER_RADIUS, -OUTER_RADIUS / 2),
    s3d.arc(center=(0, -OUTER_RADIUS / 2), r=INNER_RADIUS, start=180, end=0),
])
part = s3d.extrude("swept semicircular block", outline, PROFILE_SIDE)
s3d.chamfer(part, WALL_CHAMFER, edges="bottom", angle=20)
s3d.fillet(part, TOP_FILLET, edges="top")
s3d.hole(part, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=(0, ARC_RADIUS - OUTER_RADIUS / 2))