import sand3d as s3d

HOUSING_LENGTH = 80.0
BASE_WIDTH = 30.0
TOP_WIDTH = 15.0
HEIGHT_DIM = 20.0
WALL_THICKNESS = 4.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = WALL_THICKNESS + 2.0
NUM_DETENTS = 4

outer = s3d.loft("housing", s3d.at(s3d.rect(BASE_WIDTH, HEIGHT_DIM), z=0), s3d.at(s3d.rect(TOP_WIDTH, HEIGHT_DIM), z=HOUSING_LENGTH))
inner = s3d.loft("inner", s3d.at(s3d.rect(BASE_WIDTH - 2 * WALL_THICKNESS, HEIGHT_DIM - 2 * WALL_THICKNESS), z=0), s3d.at(s3d.rect(TOP_WIDTH - 2 * WALL_THICKNESS, HEIGHT_DIM - 2 * WALL_THICKNESS), z=HOUSING_LENGTH))
s3d.cut(outer, inner)

def detent(z):
    width = BASE_WIDTH - (BASE_WIDTH - TOP_WIDTH) * (z / HOUSING_LENGTH)
    cutter = s3d.box("detent cutter", SLOT_DEPTH + WALL_THICKNESS / 2, SLOT_WIDTH, SLOT_DEPTH)
    return s3d.at(cutter, x=width / 2 - (SLOT_DEPTH + WALL_THICKNESS / 2) / 2, y=0, z=z - SLOT_DEPTH / 2)

s3d.cut(outer, detent(HOUSING_LENGTH / 5), detent(2 * HOUSING_LENGTH / 5), detent(3 * HOUSING_LENGTH / 5), detent(4 * HOUSING_LENGTH / 5))