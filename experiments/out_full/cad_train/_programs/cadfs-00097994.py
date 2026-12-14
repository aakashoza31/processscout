import sand3d as s3d

OUTER_WIDTH = 50.8
OUTER_HEIGHT = 50.8
OUTER_RADIUS = 6.35
INNER_WIDTH = 44.45
INNER_HEIGHT = 44.45
INNER_RADIUS = 3.175
EXTRUSION_DEPTH = 508.0

outer = s3d.extrude("rounded_rectangular_tube", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_RADIUS), EXTRUSION_DEPTH)
inner = s3d.extrude("inner_opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT, r=INNER_RADIUS), EXTRUSION_DEPTH)
s3d.cut(outer, inner)