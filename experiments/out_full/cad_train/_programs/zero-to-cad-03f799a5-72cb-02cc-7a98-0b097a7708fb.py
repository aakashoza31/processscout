import sand3d as s3d

BLOCK_LEN = 80
BLOCK_WID = 40
BLOCK_HGT = 20
RIB_LEN = 70
RIB_WID = 20
RIB_HGT = 10
HOLE_DIA = 12
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 60
MOUNT_HOLE_OFFSET_Y = 10
FILLET_RADIUS_RIB_BASE = 2
EDGE_FILLET_RADIUS = 1

base = s3d.extrude("Part", s3d.rect(BLOCK_LEN, BLOCK_WID), BLOCK_HGT)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_LEN, RIB_WID), RIB_HGT), z=BLOCK_HGT)
part = s3d.join(base, rib)
s3d.hole(part, HOLE_DIA)
s3d.fillet(part, FILLET_RADIUS_RIB_BASE, edges="side")
s3d.soften(part, EDGE_FILLET_RADIUS, angle=1)