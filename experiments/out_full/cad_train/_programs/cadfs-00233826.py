import sand3d as s3d

OUTER_RADIUS = 3.75
INNER_RADIUS = 2.5
DEPTH = 2.5
FILLET_RADIUS = 0.5

ring_profile = s3d.poly([
    (INNER_RADIUS, 0),
    (OUTER_RADIUS - FILLET_RADIUS, 0),
    s3d.arc(center=(OUTER_RADIUS - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (OUTER_RADIUS, DEPTH - FILLET_RADIUS),
    s3d.arc(center=(OUTER_RADIUS - FILLET_RADIUS, DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (INNER_RADIUS, DEPTH),
])
ring = s3d.revolve("FilletedRing", ring_profile)