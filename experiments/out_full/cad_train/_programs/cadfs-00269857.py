import sand3d as s3d
OUTER_WIDTH = 10.16
OUTER_HEIGHT = 25.4
INNER_WIDTH = 6.604
INNER_HEIGHT = 15.24
EXTRUSION_DEPTH = 19.98
CORNER_RADIUS = 5.08
outer = s3d.extrude("RoundedOuter", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), EXTRUSION_DEPTH)
opening = s3d.extrude("Opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT), EXTRUSION_DEPTH)
s3d.cut(outer, opening)