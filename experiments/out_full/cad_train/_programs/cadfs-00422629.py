import sand3d as s3d

OUTER_RADIUS = 20.0
EXTRUSION_DEPTH = 18.0
FILLET_RADIUS = 5.0

profile = s3d.poly([(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, EXTRUSION_DEPTH - FILLET_RADIUS), s3d.arc(center=(OUTER_RADIUS - FILLET_RADIUS, EXTRUSION_DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (0, EXTRUSION_DEPTH)])
body = s3d.revolve("FilletedCylinder", profile)