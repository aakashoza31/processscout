import sand3d as s3d

INNER_DIAMETER = 11.1125
OUTER_DIAMETER = 15.875
DEPTH = 12.7
FILLET_RADIUS = 0.794

inner_radius = INNER_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
profile = s3d.poly([
    (inner_radius, 0),
    (outer_radius - FILLET_RADIUS, 0),
    s3d.arc(center=(outer_radius - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (outer_radius, DEPTH - FILLET_RADIUS),
    s3d.arc(center=(outer_radius - FILLET_RADIUS, DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (outer_radius - FILLET_RADIUS, DEPTH),
    (inner_radius, DEPTH),
])
part = s3d.revolve("FilletedAnnularSolid", profile)