import sand3d as s3d
OUTER_HALF = 10
POCKET_HALF = 8.5
POCKET_DEPTH = 1
OUTER_WIDTH = 2 * OUTER_HALF
POCKET_WIDTH = 2 * POCKET_HALF
part = s3d.box("Part", OUTER_WIDTH, OUTER_WIDTH, OUTER_WIDTH)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=part.face("top"))
side_frames = [s3d.Frame((OUTER_HALF, 0, OUTER_HALF), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-OUTER_HALF, 0, OUTER_HALF), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, OUTER_HALF, OUTER_HALF), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((0, -OUTER_HALF, OUTER_HALF), normal=(0, -1, 0), up=(0, 0, 1))]
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=side_frames)