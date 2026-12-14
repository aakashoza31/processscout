import sand3d as s3d

RADIUS = 10.0
LENGTH = 340.0
FILLET_RADIUS = 10.0
STRAIGHT_HEIGHT = LENGTH - FILLET_RADIUS
FILLET_CENTER_RADIUS = RADIUS - FILLET_RADIUS

profile = s3d.poly([
    (0, 0),
    (RADIUS, 0),
    (RADIUS, STRAIGHT_HEIGHT),
    s3d.arc(center=(FILLET_CENTER_RADIUS, STRAIGHT_HEIGHT), r=FILLET_RADIUS, start=0, end=90),
    (0, LENGTH),
])
body = s3d.revolve("FilletedCylinder", profile)