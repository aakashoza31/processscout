import sand3d as s3d

OUTER_HALF_WIDTH = 25.4
INNER_HALF_WIDTH = 20.4
EXTRUSION_DEPTH = 1000.0

outer_width = 2 * OUTER_HALF_WIDTH
inner_width = 2 * INNER_HALF_WIDTH

outer = s3d.box("SquareTubeOuter", outer_width, outer_width, EXTRUSION_DEPTH)
inner = s3d.box("SquareTubeVoid", inner_width, inner_width, EXTRUSION_DEPTH)
s3d.cut(outer, inner)
