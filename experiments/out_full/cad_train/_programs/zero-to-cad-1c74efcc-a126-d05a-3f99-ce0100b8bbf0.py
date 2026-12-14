import sand3d as s3d

BLOCK_LEN = 80.0
BLOCK_WID = 50.0
BLOCK_HT = 20.0
WALL_THICK = 3.0
CHANNEL_WID = 30.0
CHANNEL_HT = 12.0
FILLET_RAD = 2.0
CHAMFER_DIST = 1.0
RIB_LEN = 60.0
RIB_WID = 5.0
RIB_HT = 3.0
HOLE_DIA = 4.0
HOLE_SPACING = 30.0

outer = s3d.extrude("outer", s3d.rect(BLOCK_LEN, BLOCK_WID, r=FILLET_RAD), BLOCK_HT)
channel = s3d.at(s3d.extrude("channel", s3d.rect(BLOCK_LEN, CHANNEL_WID, r=FILLET_RAD), CHANNEL_HT), z=(BLOCK_HT - CHANNEL_HT) / 2)
outer = s3d.cut(outer, channel)
s3d.chamfer(outer, CHAMFER_DIST, edges="top")
s3d.hole(outer, HOLE_DIA, depth=WALL_THICK + CHANNEL_WID / 2, on=s3d.grid(2, 1, HOLE_SPACING).move(y=-BLOCK_WID / 2, z=WALL_THICK / 2 + 2).turn(rx=90))
rib = s3d.at(s3d.box("top rib", RIB_LEN, RIB_WID, RIB_HT), z=BLOCK_HT)
outer = s3d.join(outer, rib)