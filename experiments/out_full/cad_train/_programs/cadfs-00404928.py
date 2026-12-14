import sand3d as s3d

RADIUS = 25.4
HEIGHT = 25.4
FILLET_RADIUS = 12.7
STRAIGHT_HEIGHT = HEIGHT - FILLET_RADIUS

profile = s3d.poly([(0, 0), (RADIUS, 0), (RADIUS, STRAIGHT_HEIGHT), s3d.arc(center=(RADIUS - FILLET_RADIUS, STRAIGHT_HEIGHT), r=FILLET_RADIUS, start=0, end=90), (0, HEIGHT)])
body = s3d.revolve("RoundedCylinder", profile)