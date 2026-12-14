import sand3d as s3d

BASE_WIDTH = 60
BASE_DEPTH = 36
KNOB_HEIGHT = 20
FLAT_WIDTH = 30
FLAT_DEPTH = 8
FLAT_CUT_HEIGHT = 12

knob = s3d.box("Knob", BASE_WIDTH, BASE_DEPTH, KNOB_HEIGHT)
side = s3d.Frame((BASE_WIDTH / 2, -BASE_DEPTH / 4, (KNOB_HEIGHT - FLAT_CUT_HEIGHT) / 2), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.pocket(knob, s3d.rect(FLAT_WIDTH, FLAT_CUT_HEIGHT), depth=FLAT_DEPTH, on=side)