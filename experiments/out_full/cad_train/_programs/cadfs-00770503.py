import sand3d as s3d

RADIUS = 4
THICKNESS = 2
POCKET_WIDTH = 3
POCKET_DEPTH = 1
CIRCLE_SEGMENTS = 32

disk = s3d.cylinder("disk", RADIUS * 2, THICKNESS)
s3d.pocket(disk, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH)