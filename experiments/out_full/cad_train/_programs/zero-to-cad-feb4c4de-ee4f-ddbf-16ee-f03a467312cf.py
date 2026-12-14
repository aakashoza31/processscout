import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 12.0
THROUGH_HOLE_DIA = 20.0
CAVITY_LENGTH = 40.0
CAVITY_WIDTH = 30.0
CAVITY_DEPTH = 6.0
MOUNT_HOLE_DIA = 6.0
MOUNT_OFFSET = 12.0
CBORE_R1 = 2.0
CBORE_R2 = 5.0
CBORE_DEPTH = 3.0
EDGE_FILLET_RADIUS = 5.0
TOP_CHAMFER = 0.8
RIB_WIDTH = 10.0
RIB_HEIGHT = 8.0
RIB_OFFSET = 15.0

rib_depth = BLOCK_THICKNESS / 2
rib_clearance = TOP_CHAMFER
base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=EDGE_FILLET_RADIUS), BLOCK_THICKNESS)
base = s3d.at(base, z=BLOCK_THICKNESS / 2 + rib_depth / 2 + rib_clearance)
s3d.chamfer(base, TOP_CHAMFER, edges="top")
s3d.hole(base, THROUGH_HOLE_DIA)
s3d.hole(base, CBORE_R1, on=s3d.grid(2, 2, BLOCK_LENGTH - 2 * MOUNT_OFFSET, BLOCK_WIDTH - 2 * MOUNT_OFFSET), cbore=(CBORE_R2, CBORE_DEPTH))
rib = s3d.at(s3d.box("bottom_rib", RIB_WIDTH, RIB_HEIGHT, rib_depth + rib_clearance), x=RIB_OFFSET, z=rib_depth / 2 + rib_clearance)
s3d.join(base, rib)