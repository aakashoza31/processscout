import sand3d as s3d

OUTER_RADIUS = 35.0
INNER_RADIUS = 30.0
DEPTH = 25.0
FILLET_RADIUS = 5.0

part = s3d.revolve("RoundedAnnulus", s3d.poly([
    (INNER_RADIUS, 0),
    (INNER_RADIUS, DEPTH),
    s3d.arc(center=(INNER_RADIUS, DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=0),
    (OUTER_RADIUS, FILLET_RADIUS),
    s3d.arc(center=(INNER_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=-90),
]))