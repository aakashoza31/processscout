import sand3d as s3d

LENGTH = 80.0
THICKNESS = 8.0
HEIGHT = 12.0
CORNER_FILLET = 2.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 5.0
GROOVE_OFFSET = 0.0

bar = s3d.extrude("guide", s3d.rect(LENGTH, THICKNESS, r=CORNER_FILLET), HEIGHT)
s3d.pocket(bar, s3d.rect(GROOVE_WIDTH, GROOVE_DEPTH), depth=HEIGHT, on=bar.face("top").move(y=GROOVE_OFFSET))