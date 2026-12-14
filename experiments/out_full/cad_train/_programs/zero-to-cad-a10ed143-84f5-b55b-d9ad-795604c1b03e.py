import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 10.0
RIB_LENGTH = 60.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 12.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
NOTCH_RADIUS = 5.0
RIB_SPACING = 15.0

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT)
s3d.hole(base, 2 * NOTCH_RADIUS, on=[(-BLOCK_LENGTH / 4, 0), (BLOCK_LENGTH / 4, 0)])
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(1, 3, 0, BLOCK_WIDTH / 4).move(z=BLOCK_HEIGHT))

rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=0)
s3d.join(base, rib)

def side_rib(y):
    return s3d.at(s3d.box("side rib", RIB_WIDTH, BLOCK_HEIGHT, RIB_WIDTH), x=RIB_WIDTH / 2, y=y, z=-RIB_WIDTH / 2)

s3d.join(base, side_rib(-BLOCK_LENGTH / 2 + RIB_SPACING), side_rib(BLOCK_LENGTH / 2 - RIB_SPACING))
s3d.transform(base, z=RIB_WIDTH / 2)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")