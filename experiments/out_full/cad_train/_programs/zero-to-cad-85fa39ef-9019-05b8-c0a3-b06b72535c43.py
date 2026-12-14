import sand3d as s3d

OUTER_DIA = 80.0
LENGTH = 50.0
WALL_THICK = 6.0
INNER_DIA = OUTER_DIA - 2 * WALL_THICK
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = WALL_THICK + 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_OVERLAP = 0.5
RIB_LENGTH = LENGTH - 20.0
NUM_RIBS = 4
RIB_SPACING = (LENGTH - 2 * 10.0) / (NUM_RIBS - 1)
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
KEYWAY_X = OUTER_DIA / 2 - KEYWAY_DEPTH / 2
RIB_X = OUTER_DIA / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP

housing = s3d.tube("housing", OUTER_DIA, INNER_DIA, LENGTH)
keyway = s3d.box("keyway", KEYWAY_DEPTH, KEYWAY_WIDTH, LENGTH)
keyway = s3d.at(keyway, x=KEYWAY_X, z=-LENGTH / 2)
s3d.cut(housing, keyway)
s3d.fillet(housing, FILLET_RADIUS, edges="cut")

def rib_at(z):
    rib = s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, RIB_LENGTH)
    return s3d.at(rib, x=RIB_X, z=z - RIB_LENGTH / 2)

ribs = [rib_at(-LENGTH / 2 + 10 + i * RIB_SPACING) for i in range(NUM_RIBS)]
s3d.join(housing, ribs)
s3d.chamfer(housing, CHAMFER_DIST, angle=80)