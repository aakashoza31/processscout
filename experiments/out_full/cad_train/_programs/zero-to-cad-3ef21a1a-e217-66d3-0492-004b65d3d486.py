import sand3d as s3d
LENGTH = 20
WIDTH = 20
HEIGHT = 8
FILLET_RADIUS = 1.5
plate = s3d.extrude("RoundedBox", s3d.rect(LENGTH, WIDTH, r=FILLET_RADIUS), HEIGHT)