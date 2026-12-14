import sand3d as s3d
OUTER_RADIUS = 7.5
HOLE_RADIUS = 1.0
DEPTH = 7.0
FILLET_RADIUS = 2.5
profile = s3d.poly([
    (HOLE_RADIUS, 0),
    (OUTER_RADIUS - FILLET_RADIUS, 0),
    s3d.arc(center=(OUTER_RADIUS - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (OUTER_RADIUS, DEPTH - FILLET_RADIUS),
    s3d.arc(center=(OUTER_RADIUS - FILLET_RADIUS, DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (HOLE_RADIUS, DEPTH),
])
solid = s3d.revolve("Annular solid", profile)