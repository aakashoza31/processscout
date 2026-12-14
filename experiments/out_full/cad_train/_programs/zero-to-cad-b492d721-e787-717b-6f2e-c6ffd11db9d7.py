import sand3d as s3d

LENGTH = 100
WIDTH = 40
HEIGHT = 20
CORNER = 2
BEVEL = 1
SLOT_LENGTH = 34
SLOT_WIDTH = 34
SLOT_DEPTH = 5
HOLE_D = 4
HOLE_X = 10
HOLE_Y = 8

body = s3d.extrude("body", s3d.rect(LENGTH, WIDTH, r=CORNER), HEIGHT)
s3d.pocket(body, s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=1), depth=SLOT_DEPTH,
           on=s3d.Frame((LENGTH / 2 - SLOT_LENGTH / 2, 0, HEIGHT)))
s3d.hole(body, HOLE_D, on=[(0, -HOLE_Y), (0, HOLE_Y)])
s3d.chamfer(body, BEVEL, edges="top")