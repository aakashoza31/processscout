import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
CUTOUT_LENGTH = 40.0
CUTOUT_WIDTH = 30.0
CUTOUT_DEPTH = 15.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
RIB_OFFSET = 5.0

base = s3d.extrude("Block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DISTANCE), BLOCK_HEIGHT)
cutout = s3d.at(s3d.extrude("Cutout", s3d.rect(CUTOUT_LENGTH, CUTOUT_WIDTH, chamfer=CHAMFER_DISTANCE), CUTOUT_DEPTH), z=BLOCK_HEIGHT-CUTOUT_DEPTH)
s3d.cut(base, cutout)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, 2*HOLE_OFFSET))
rib_length = BLOCK_WIDTH - 2*RIB_OFFSET
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), x=BLOCK_LENGTH/2+RIB_THICKNESS/2)
rib_other = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(base, rib, rib_other)