import sand3d as s3d
import math
OUTER_RADIUS = 25.4
OUTER_DEPTH = 24.3078
OUTER_DRAFT_ANGLE = 45
INNER_RADIUS = 22.225
INNER_DEPTH = 18.034
INNER_DRAFT_ANGLE = 45
CUT_WIDTH = 2 * OUTER_RADIUS
CUT_REACH = 26.16
CUT_DEPTH = 28.448
outer = s3d.cone("Tapered shell", 2 * OUTER_RADIUS, OUTER_DEPTH, d2=2 * (OUTER_RADIUS - OUTER_DEPTH * math.tan(math.radians(OUTER_DRAFT_ANGLE))))
inner = s3d.at(s3d.cone("Tapered cavity", 2 * INNER_RADIUS, INNER_DEPTH, d2=2 * (INNER_RADIUS - INNER_DEPTH * math.tan(math.radians(INNER_DRAFT_ANGLE)))), z=0)
s3d.cut(outer, inner)
s3d.split(outer, s3d.Frame((0, 0, 0), normal=(0, 1, 0)), keep="above")