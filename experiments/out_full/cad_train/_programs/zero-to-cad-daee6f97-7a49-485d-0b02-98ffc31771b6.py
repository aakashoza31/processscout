import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 50
BLOCK_HEIGHT = 30
KEYSEAT_WIDTH = 20
KEYSEAT_HEIGHT = 12
KEYSEAT_DEPTH = 10
CHAMFER_SIZE = 2
DOWEL_DIAMETER = 8
DOWEL_DEPTH = 25
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_SPACING_X = 30
MOUNT_HOLE_SPACING_Y = 20
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_DEPTH = 5
RIB_SPACING = 12

part = s3d.box("Part", BLOCK_WIDTH, BLOCK_LENGTH, BLOCK_HEIGHT)
keyseat = s3d.box("keyseat cutter", KEYSEAT_DEPTH, KEYSEAT_WIDTH, KEYSEAT_HEIGHT)
keyseat = s3d.at(keyseat, x=BLOCK_WIDTH / 2 - KEYSEAT_DEPTH / 2, z=KEYSEAT_HEIGHT / 2)
s3d.cut(part, keyseat)
post = s3d.cylinder("keyseat post", KEYSEAT_WIDTH / 2, KEYSEAT_DEPTH)
post = s3d.at(post, x=BLOCK_WIDTH / 2 - KEYSEAT_DEPTH, y=0, z=KEYSEAT_HEIGHT / 2, ry=90)
s3d.join(part, post)
s3d.hole(part, DOWEL_DIAMETER, depth=DOWEL_DEPTH,
         on=s3d.Frame((-BLOCK_WIDTH / 2, 0, BLOCK_HEIGHT / 2), normal=(-1, 0, 0)))
s3d.hole(part, MOUNT_HOLE_DIAMETER,
         on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y,
                     on=part.face("top")))
s3d.pocket(part, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH,
           on=s3d.grid(3, 1, RIB_SPACING, 0, on=part.face("top")).move(x=-1))
s3d.chamfer(part, CHAMFER_SIZE)