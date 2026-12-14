import sand3d as s3d

RADIUS = 6.35
HEIGHT = 25.0
FILLET_RADIUS = 3.0

profile = s3d.poly([(0, 0), (RADIUS, 0), (RADIUS, HEIGHT - FILLET_RADIUS), s3d.arc(center=(RADIUS - FILLET_RADIUS, HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (0, HEIGHT)])
s3d.revolve("FilletedCylinder", profile)