import sand3d as s3d

PLATE_WIDTH = 482.6
PLATE_HEIGHT = 464.185
PLATE_DEPTH = 19.304
HOLE_CENTER_Y = 130.4925
SMALL_HOLE_DIAMETER = 73.914
LARGE_HOLE_OFFSET_X = 152.44
LARGE_HOLE_DIAMETER = 120.65
GROOVE_DEPTH = 6.35
GROOVE_WIDTH = 19.304

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_DEPTH)
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(0, HOLE_CENTER_Y))
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=(-LARGE_HOLE_OFFSET_X, HOLE_CENTER_Y))
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=(LARGE_HOLE_OFFSET_X, HOLE_CENTER_Y))
# The recessed channels are rectangular pockets cut in from the lower face.
s3d.pocket(plate, s3d.rect(GROOVE_WIDTH, PLATE_HEIGHT), depth=GROOVE_DEPTH, on=plate.face("bottom").move(x=-PLATE_WIDTH / 2 + GROOVE_WIDTH / 2))
s3d.pocket(plate, s3d.rect(GROOVE_WIDTH, PLATE_HEIGHT), depth=GROOVE_DEPTH, on=plate.face("bottom").move(x=PLATE_WIDTH / 2 - GROOVE_WIDTH / 2))
s3d.pocket(plate, s3d.rect(PLATE_WIDTH, GROOVE_WIDTH), depth=GROOVE_DEPTH, on=plate.face("bottom").move(y=PLATE_HEIGHT / 2 - GROOVE_WIDTH / 2))
s3d.pocket(plate, s3d.rect(PLATE_WIDTH, GROOVE_WIDTH), depth=GROOVE_DEPTH, on=plate.face("bottom").move(y=(67.3735 + 48.0695) / 2))