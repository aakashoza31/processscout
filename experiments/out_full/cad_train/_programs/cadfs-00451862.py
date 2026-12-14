import sand3d as s3d

OUTER_RADIUS = 36.32
BODY_DEPTH = 152.654
FILLET_RADIUS = 35.57
FLAT_RADIUS = OUTER_RADIUS - FILLET_RADIUS

profile = s3d.poly([
    (0, 0),
    (FLAT_RADIUS, 0),
    s3d.arc(center=(FLAT_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (OUTER_RADIUS, BODY_DEPTH - FILLET_RADIUS),
    s3d.arc(center=(FLAT_RADIUS, BODY_DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (FLAT_RADIUS, BODY_DEPTH),
    (0, BODY_DEPTH),
])
body = s3d.revolve("FilletedCylinder", profile)