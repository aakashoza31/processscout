import sand3d as s3d

SIDE = 20
POCKET_RADIUS = 2.6
POCKET_DEPTH = 1

block = s3d.box("Block", SIDE, SIDE, SIDE)
pocket_frames = [s3d.Frame((0, 0, SIDE)), s3d.Frame((SIDE / 4, SIDE / 4, SIDE))]
s3d.pocket(block, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=pocket_frames)