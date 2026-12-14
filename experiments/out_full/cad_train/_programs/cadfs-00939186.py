import sand3d as s3d

OUTER_WIDTH = 15.5
OUTER_HEIGHT = 10
INNER_WIDTH = 13.5
INNER_HEIGHT = 8
CORNER_RADIUS = 1
EXTRUSION_DEPTH = 12.5

outer = s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS)
inner = s3d.rect(INNER_WIDTH, INNER_HEIGHT, r=CORNER_RADIUS)
frame = s3d.extrude("Rounded rectangular extrusion", outer, EXTRUSION_DEPTH)
s3d.pocket(frame, inner, depth=EXTRUSION_DEPTH)