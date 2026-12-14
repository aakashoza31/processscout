import sand3d as s3d
OUTER_HALF_WIDTH = 38.1
CORNER_RADIUS = 6.35
INNER_RADIUS = 25.4
EXTRUSION_DEPTH = 304.8
outer = s3d.rect(OUTER_HALF_WIDTH * 2, OUTER_HALF_WIDTH * 2, r=CORNER_RADIUS)
inner = s3d.circle(INNER_RADIUS * 2)
profile = s3d.offset(outer, 0)
part = s3d.extrude("RoundedSquareTube", outer, EXTRUSION_DEPTH, both=True)
s3d.hole(part, INNER_RADIUS * 2)