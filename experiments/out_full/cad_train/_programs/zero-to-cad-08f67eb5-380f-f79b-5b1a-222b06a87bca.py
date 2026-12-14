import sand3d as s3d
BOX_LENGTH = 30
BOX_WIDTH = 12
BOX_HEIGHT = 20
POCKET_LENGTH = 10
POCKET_WIDTH = 5
POCKET_DEPTH = 2
part = s3d.box("PocketedBox", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.pocket(part, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=part.face("top"))