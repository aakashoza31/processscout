import sand3d as s3d

LENGTH = 80.0
WIDTH = 50.0
HEIGHT = 30.0
WALL = 2.0
LATCH_WIDTH = 20.0
LATCH_THICK = 1.5
FILLET_RADIUS = 0.5

body = s3d.extrude("Body", s3d.rect(LENGTH, WIDTH, r=FILLET_RADIUS), HEIGHT)
s3d.pocket(body, s3d.rect(LATCH_WIDTH, LATCH_THICK), depth=WALL / 2, on=s3d.Frame((0, WIDTH / 2 - WALL - LATCH_THICK / 2, HEIGHT)))