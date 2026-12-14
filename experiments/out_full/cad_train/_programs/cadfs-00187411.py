import sand3d as s3d
OUTER_RADIUS = 20.0
DEPTH = 50.0
FILLET_RADIUS = 10.0
STRAIGHT_HEIGHT = DEPTH - FILLET_RADIUS
FILLET_CENTER_RADIUS = OUTER_RADIUS - FILLET_RADIUS
shoulder = s3d.arc(center=(FILLET_CENTER_RADIUS, STRAIGHT_HEIGHT), r=FILLET_RADIUS, start=0, end=90)
profile = s3d.poly([(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, STRAIGHT_HEIGHT), shoulder, (0, DEPTH)])
body = s3d.revolve("FilletedCylinder", profile)