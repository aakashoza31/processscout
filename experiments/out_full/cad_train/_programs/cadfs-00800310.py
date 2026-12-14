import sand3d as s3d

RADIUS = 11.74
HEIGHT = 15.6
FILLET_RADIUS = 5.0

s3d.revolve("FilletedExtrusion", s3d.poly([(0, 0), (RADIUS, 0), (RADIUS, HEIGHT - FILLET_RADIUS), s3d.arc(center=(RADIUS - FILLET_RADIUS, HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (0, HEIGHT)]))