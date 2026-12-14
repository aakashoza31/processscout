import sand3d as s3d
RADIUS = 38.55
DEPTH = 76.2
FILLET_RADIUS = 5.08
profile = s3d.poly([(0, 0), (RADIUS, 0), (RADIUS, DEPTH - FILLET_RADIUS), s3d.arc(center=(RADIUS - FILLET_RADIUS, DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (0, DEPTH)])
body = s3d.revolve("FilletedCylinder", profile)