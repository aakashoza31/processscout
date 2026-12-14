import sand3d as s3d

LENGTH = 58.0
WIDTH = 31.0
HEIGHT = 15.0
CORNER_RADIUS = 2.0

block = s3d.extrude("RoundedBlock", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), HEIGHT)