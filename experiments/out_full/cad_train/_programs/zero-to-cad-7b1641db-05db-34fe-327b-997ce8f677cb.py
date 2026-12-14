import sand3d as s3d

L = 70.0
W = 40.0
T = 8.0
RIB_H = 12.0
RIB_T = 4.0
RIB_OFFSET = 10.0
HOLE_D = 6.0
HOLE_PITCH = 30.0
HOLE_EDGE = 12.0
GUSSET_H = 20.0
OUTER_FILLET = 2.0
INNER_FILLET = 0.8
CHAMFER = 1.0
SLOT_WIDTH = 12.0
SLOT_LEN = L - 2 * HOLE_EDGE

base = s3d.box("base", L, W, T)
s3d.fillet(base, OUTER_FILLET, edges="all")
rib = s3d.at(s3d.box("rib", RIB_T, W - 2 * RIB_OFFSET, RIB_H), z=T)
s3d.join(base, rib)
s3d.hole(base, HOLE_D, on=s3d.grid(2, 2, L - 2 * HOLE_EDGE, HOLE_PITCH))
s3d.pocket(base, s3d.rect(SLOT_LEN, SLOT_WIDTH, r=INNER_FILLET), depth=T / 2, on=base.face("top"))
s3d.chamfer(base, CHAMFER, edges="all")