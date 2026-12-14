import sand3d as s3d
import math

OUTER_RADIUS = 38.1
INNER_RADIUS = OUTER_RADIUS / 2.0
BODY_DEPTH = 50.8
WALL_BASE_Y = -38.1
ARC_CHORD_Y = 12.7
SIDE_X = math.sqrt(OUTER_RADIUS * OUTER_RADIUS - ARC_CHORD_Y * ARC_CHORD_Y)
CROSS_HOLE_RADIUS = INNER_RADIUS / 2.0
CROSS_HOLE_CENTER_Z = 25.4
CROSS_HOLE_DEPTH = 25.4
CHAMFER_WIDTH = 1.524
FILLET_RADIUS = 5.08

body = s3d.extrude("ArchedBody", s3d.poly([(-SIDE_X, WALL_BASE_Y), (SIDE_X, WALL_BASE_Y), (SIDE_X, ARC_CHORD_Y), s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=math.degrees(math.asin(ARC_CHORD_Y / OUTER_RADIUS)), end=180 - math.degrees(math.asin(ARC_CHORD_Y / OUTER_RADIUS))), (-SIDE_X, WALL_BASE_Y)]), BODY_DEPTH)
s3d.hole(body, INNER_RADIUS * 2)
s3d.hole(body, CROSS_HOLE_RADIUS * 2, on=s3d.Frame((0, WALL_BASE_Y, CROSS_HOLE_CENTER_Z), normal=(0, -1, 0)), depth=CROSS_HOLE_DEPTH)