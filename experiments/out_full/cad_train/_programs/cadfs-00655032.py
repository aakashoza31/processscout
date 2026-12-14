import sand3d as s3d

RADIUS = 3.3
LENGTH = 46.482
OFFSET = 25.4
FILLET_RADIUS = 2.45

profile = s3d.poly([
    (0, 0),
    (RADIUS - FILLET_RADIUS, 0),
    s3d.arc(center=(RADIUS - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (RADIUS, LENGTH - FILLET_RADIUS),
    s3d.arc(center=(RADIUS - FILLET_RADIUS, LENGTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (0, LENGTH),
])
shape = s3d.revolve("RoundedExtrusion", profile)