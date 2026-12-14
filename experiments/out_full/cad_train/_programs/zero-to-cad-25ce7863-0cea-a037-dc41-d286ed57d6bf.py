import sand3d as s3d

WIDTH = 80
DEPTH = 60
HEIGHT = 6
FILLET_RADIUS = 2

plate = s3d.extrude("rounded_box", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), HEIGHT)