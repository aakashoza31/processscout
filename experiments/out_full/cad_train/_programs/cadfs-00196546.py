import sand3d as s3d

BAR_WIDTH = 3.0
BAR_HEIGHT = 3.0
BAR_LENGTH = 50.0
FILLET_RADIUS = 0.3
FILLET_SEGMENTS = 6

bar = s3d.extrude("FilletedBar", s3d.rect(BAR_WIDTH, BAR_LENGTH), BAR_HEIGHT)
bar = s3d.fillet(bar, FILLET_RADIUS)