import sand3d as s3d

LENGTH = 228.6
WIDTH = 12.7
DEPTH = 6.35
CORNER_RADIUS = 5.08

bar = s3d.extrude("RoundedBar", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), DEPTH)