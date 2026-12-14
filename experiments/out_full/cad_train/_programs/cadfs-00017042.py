import sand3d as s3d
import math

OUTER_RADIUS = 31.75
INNER_RADIUS = 19.05
DEPTH = 25.4
CROSS_HOLE_RADIUS = 3.175
CROSS_HOLE_OFFSET = -12.7
CHORD_Y = 15.43
CHORD_X = math.sqrt(OUTER_RADIUS ** 2 - CHORD_Y ** 2)

part = s3d.cylinder("outer", 2 * OUTER_RADIUS, DEPTH)
inner = s3d.cylinder("inner", 2 * INNER_RADIUS, DEPTH)
s3d.cut(part, inner)
clip = s3d.at(s3d.box("clip", CHORD_X + 2 * OUTER_RADIUS, 4 * OUTER_RADIUS, DEPTH), x=(CHORD_X - 2 * OUTER_RADIUS) / 2)
s3d.intersect(part, clip)
part = s3d.at(part, x=(OUTER_RADIUS - CHORD_X) / 2, z=0)
frame = s3d.Frame((CHORD_X + (OUTER_RADIUS - CHORD_X) / 2, 0, 0), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.hole(part, 2 * CROSS_HOLE_RADIUS, on=frame, depth=DEPTH)