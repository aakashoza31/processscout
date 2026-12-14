import sand3d as s3d

WIDTH = 20
DEPTH = 20
HEIGHT = 10
FILLET_RADIUS = 1

rounded_box = s3d.extrude("RoundedBox", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), HEIGHT)