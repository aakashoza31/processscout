import sand3d as s3d

BLOCK_WIDTH = 70.0
BLOCK_DEPTH = 30.0
BLOCK_HEIGHT = 15.0
RIB_WIDTH = 50.0
RIB_HEIGHT = 5.0
RIB_DEPTH = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
M12_DIA = 12.0

base = s3d.extrude("base", s3d.rect(BLOCK_WIDTH, BLOCK_DEPTH, r=FILLET_RADIUS), BLOCK_HEIGHT)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH, taper=0)
rib = s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top")
rib = s3d.at(rib, z=BLOCK_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, M12_DIA, depth=BLOCK_HEIGHT + RIB_DEPTH)