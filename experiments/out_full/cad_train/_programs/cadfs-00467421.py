import sand3d as s3d
RADIUS = 40.75
HEIGHT = 150
FILLET_RADIUS = 20
body = s3d.revolve("FilletedExtrusion", s3d.poly([(0, 0), (RADIUS, 0), (RADIUS, HEIGHT - FILLET_RADIUS), s3d.arc(center=(RADIUS - FILLET_RADIUS, HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (0, HEIGHT)]))