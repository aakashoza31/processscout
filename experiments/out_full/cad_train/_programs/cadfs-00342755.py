import sand3d as s3d

BASE_SIDE = 120
BASE_THICKNESS = 3
CORNER_OFFSET = 60
PAD_SIDE = 15
PAD_HEIGHT = 20
TOP_SIDE = 10
TOP_HEIGHT = 10
POST_X = 20.4
POST_Y = 25
POST_HEIGHT = 33
POCKET_X = 16.4
POCKET_Y = 21
POCKET_DEPTH = 30
CROSS_SLOT_WIDTH = 10
CROSS_SLOT_DEPTH = 30

part = s3d.box("Plate", BASE_SIDE, BASE_SIDE, BASE_THICKNESS)
pads = s3d.at(s3d.box("Corner pads", PAD_SIDE, PAD_SIDE, PAD_HEIGHT), on=s3d.grid(2, 2, 2 * (CORNER_OFFSET - PAD_SIDE / 2), 2 * (CORNER_OFFSET - PAD_SIDE / 2)), z=BASE_THICKNESS)
s3d.join(part, pads)
tops = s3d.at(s3d.box("Corner tops", TOP_SIDE, TOP_SIDE, TOP_HEIGHT), on=s3d.grid(2, 2, 2 * (CORNER_OFFSET - PAD_SIDE / 2), 2 * (CORNER_OFFSET - PAD_SIDE / 2)), z=BASE_THICKNESS + PAD_HEIGHT)
s3d.join(part, tops)
post = s3d.at(s3d.box("Central post", POST_X, POST_Y, POST_HEIGHT), z=0)
s3d.join(part, post)
pocket = s3d.at(s3d.box("Central pocket tool", POCKET_X, POCKET_Y, POCKET_DEPTH), z=POST_HEIGHT - POCKET_DEPTH)
s3d.cut(part, pocket)
slot = s3d.at(s3d.box("Cross slot tool", POST_X + 2, CROSS_SLOT_WIDTH, CROSS_SLOT_DEPTH), z=POST_HEIGHT - POCKET_DEPTH)
s3d.cut(part, slot)