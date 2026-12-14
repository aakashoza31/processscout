import sand3d as s3d
LENGTH = 100
HEIGHT = 45
DEPTH = 32
FILLET_RADIUS = 17
FILLET_CENTER_HEIGHT = HEIGHT - FILLET_RADIUS
FILLET_CENTER_DEPTH = FILLET_RADIUS
STRAIGHT_TOP_DEPTH = DEPTH - FILLET_RADIUS
section = s3d.poly([(0, 0), (DEPTH, 0), (DEPTH, FILLET_CENTER_HEIGHT), s3d.arc(center=(FILLET_CENTER_DEPTH, FILLET_CENTER_HEIGHT), r=FILLET_RADIUS, start=0, end=90), (0, HEIGHT)])
body = s3d.extrude("FilletedPrism", section, LENGTH, both=True)
body = s3d.at(body, x=LENGTH / 2, y=-DEPTH / 2)
body = s3d.transform(body, rx=90, rz=90)
