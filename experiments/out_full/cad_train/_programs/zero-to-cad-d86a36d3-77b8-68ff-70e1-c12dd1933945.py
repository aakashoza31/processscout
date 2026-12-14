import sand3d as s3d

LENGTH = 20
THICKNESS = 5
HEIGHT = 10
POCKET_WIDTH = 5
POCKET_HEIGHT = 4
POCKET_DEPTH = 2

part = s3d.box("Part", LENGTH, THICKNESS, HEIGHT)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=part.face("side").move(y=HEIGHT / 2))