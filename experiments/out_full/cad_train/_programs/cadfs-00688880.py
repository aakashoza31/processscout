import sand3d as s3d
import math
INNER_HALF_WIDTH = 10.16
INNER_END_Y = 34.92
INNER_ARC_MID_X = 63.5
INNER_FILLET_MID_Y = 32.8
OUTER_HALF_WIDTH = 9.652
OUTER_END_Y = 36.08
OUTER_ARC_MID_X = 64.77
OUTER_FILLET_MID_Y = 34.07
EXTRUSION_DEPTH = 1270
EXTRUSION_OFFSET = 25.4
inner = s3d.poly([
    (INNER_HALF_WIDTH, -INNER_END_Y),
    s3d.arc(through=(INNER_ARC_MID_X, 0), to=(INNER_HALF_WIDTH, INNER_END_Y)),
    s3d.arc(through=(0, INNER_FILLET_MID_Y), to=(-INNER_HALF_WIDTH, INNER_END_Y)),
    s3d.arc(through=(-INNER_ARC_MID_X, 0), to=(-INNER_HALF_WIDTH, -INNER_END_Y)),
    s3d.arc(through=(0, -INNER_FILLET_MID_Y), to=(INNER_HALF_WIDTH, -INNER_END_Y))
])
outer = s3d.poly([
    (-OUTER_HALF_WIDTH, OUTER_END_Y),
    s3d.arc(through=(-OUTER_ARC_MID_X, 0), to=(-OUTER_HALF_WIDTH, -OUTER_END_Y)),
    s3d.arc(through=(0, -OUTER_FILLET_MID_Y), to=(OUTER_HALF_WIDTH, -OUTER_END_Y)),
    s3d.arc(through=(OUTER_ARC_MID_X, 0), to=(OUTER_HALF_WIDTH, OUTER_END_Y)),
    s3d.arc(through=(0, OUTER_FILLET_MID_Y), to=(-OUTER_HALF_WIDTH, OUTER_END_Y))
])
body = s3d.extrude("ParametricTube", outer, EXTRUSION_DEPTH)
void = s3d.extrude("inner_tool", inner, EXTRUSION_DEPTH)
s3d.cut(body, void)