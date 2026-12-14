import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 40
BLOCK_HEIGHT = 20
GROOVE_WIDTH = 10
GROOVE_DEPTH = 5
BLIND_HOLE_DIA = 8
BLIND_HOLE_DEPTH = 40

result = s3d.box("result", BLOCK_WIDTH, BLOCK_HEIGHT, BLOCK_LENGTH)
s3d.pocket(result, s3d.rect(BLOCK_WIDTH, GROOVE_WIDTH), depth=GROOVE_DEPTH, on=result.face("top"))
s3d.hole(result, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=result.face("top"))