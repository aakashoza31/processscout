import sand3d as s3d

PLATE_WIDTH = 380
PLATE_HEIGHT = 235
PLATE_DEPTH = 10
INNER_WIDTH = 340
INNER_HEIGHT = 185
DEEP_POCKET_DEPTH = 3
SIDE_POCKET_WIDTH = 35
SIDE_POCKET_DEPTH = 1
SIDE_POCKET_INNER_X = 155
POCKET_HEIGHT = 75

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
s3d.pocket(plate, s3d.rect(INNER_WIDTH, INNER_HEIGHT), depth=DEEP_POCKET_DEPTH, on=plate.face("top"))
side_pockets = s3d.grid(2, 1, SIDE_POCKET_WIDTH + 1).move(y=60)
# Position the four shallow recesses on the underside, two at each side.
forbidden = 0
