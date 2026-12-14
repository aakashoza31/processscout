import sand3d as s3d

OUTER_WIDTH = 203.2
OUTER_HEIGHT = 203.2
OUTER_RADIUS = 50.8
INNER_WIDTH = 165.1
INNER_HEIGHT = 165.1
INNER_RADIUS = 31.75
DEPTH = 25.4

outer_profile = s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_RADIUS)
inner_profile = s3d.rect(INNER_WIDTH, INNER_HEIGHT, r=INNER_RADIUS)
outer = s3d.extrude("rounded rectangular ring", outer_profile, DEPTH)
inner = s3d.extrude("inner opening tool", inner_profile, DEPTH)
s3d.cut(outer, inner)