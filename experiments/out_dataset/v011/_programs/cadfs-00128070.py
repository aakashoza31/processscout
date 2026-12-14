import sand3d as s3d

INNER_RADIUS = 31.75
OUTER_RADIUS = 168.91
DEPTH = 12.7

sector = s3d.poly([
    (INNER_RADIUS, 0),
    (OUTER_RADIUS, 0),
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=90),
    (0, OUTER_RADIUS),
    (0, INNER_RADIUS),
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=90, end=0),
])
solid = s3d.extrude("Quarter annulus", sector, DEPTH)