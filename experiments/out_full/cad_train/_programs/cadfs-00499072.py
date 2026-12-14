import sand3d as s3d

X_HALF = 613.2
Y_HALF = 680.7
FRONT_DEPTH = 31.75
BACK_DEPTH = 444.5
PART_WIDTH = 2.0 * X_HALF
PART_LENGTH = 2.0 * Y_HALF

front = s3d.at(s3d.rect(PART_WIDTH, FRONT_DEPTH), on=s3d.Frame((0, -Y_HALF, FRONT_DEPTH / 2), normal=(0, -1, 0), up=(0, 0, 1)))
rear = s3d.at(s3d.rect(PART_WIDTH, BACK_DEPTH), on=s3d.Frame((0, Y_HALF, BACK_DEPTH / 2), normal=(0, -1, 0), up=(0, 0, 1)))
slab = s3d.loft("ParametricTopographicSolid", front, rear)
