import sand3d as s3d

RADIUS = 4
DEPTH = 8
FILLET_RADIUS = 0.2

profile = [(0, 0), (RADIUS - FILLET_RADIUS, 0), s3d.arc(center=(RADIUS - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0, to=None), (RADIUS, DEPTH - FILLET_RADIUS), s3d.arc(center=(RADIUS - FILLET_RADIUS, DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (0, DEPTH)]
part = s3d.revolve("FilletedCylinder", profile)