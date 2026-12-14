import sand3d as s3d

OUTER_WIDTH = 12.2
OUTER_DEPTH = 6.2
INNER_WIDTH = 8.2
INNER_DEPTH = 4.6
EXTRUSION_DEPTH = 6.0

frame = s3d.extrude("ParametricFrame", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), EXTRUSION_DEPTH)
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_DEPTH), depth=EXTRUSION_DEPTH)