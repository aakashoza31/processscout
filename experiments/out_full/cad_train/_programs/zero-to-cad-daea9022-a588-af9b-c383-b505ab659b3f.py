import sand3d as s3d

SPAN = 80.0
ARM_W = 20.0
THK = 12.0
SHELL_T = 1.5
FIN_LEN = 15.0
RIB_T = 3.0
CHAM = 0.8
HOLE_D = 8.0

INNER_SPAN = SPAN - 2 * SHELL_T
INNER_ARM_W = ARM_W - 2 * SHELL_T
INNER_FIN_LEN = FIN_LEN - 2 * SHELL_T
RIB_LEN = SPAN / 2 - ARM_W / 2 - SHELL_T
RIB_HEIGHT = THK - 2 * SHELL_T
FIN_OFFSET = SPAN / 2 + FIN_LEN / 2
INNER_FIN_OFFSET = INNER_SPAN / 2 + INNER_FIN_LEN / 2
RIB_OFFSET = ARM_W / 2 - SHELL_T

outer = s3d.box("outer_vertical", ARM_W, SPAN, THK)
outer = s3d.join(outer, s3d.box("outer_horizontal", SPAN, ARM_W, THK))
outer = s3d.join(outer, s3d.at(s3d.box("outer_fin", ARM_W, FIN_LEN, THK), y=FIN_OFFSET))
outer = s3d.join(outer, s3d.at(s3d.box("outer_fin", ARM_W, FIN_LEN, THK), y=-FIN_OFFSET))
outer = s3d.join(outer, s3d.at(s3d.box("outer_fin", FIN_LEN, ARM_W, THK), x=FIN_OFFSET))
outer = s3d.join(outer, s3d.at(s3d.box("outer_fin", FIN_LEN, ARM_W, THK), x=-FIN_OFFSET))

inner = s3d.at(s3d.box("inner_vertical", INNER_ARM_W, INNER_SPAN, RIB_HEIGHT), z=SHELL_T)
inner = s3d.join(inner, s3d.at(s3d.box("inner_horizontal", INNER_SPAN, INNER_ARM_W, RIB_HEIGHT), z=SHELL_T))
inner = s3d.join(inner, s3d.at(s3d.box("inner_fin", INNER_ARM_W, INNER_FIN_LEN, RIB_HEIGHT), y=INNER_FIN_OFFSET, z=SHELL_T))
inner = s3d.join(inner, s3d.at(s3d.box("inner_fin", INNER_ARM_W, INNER_FIN_LEN, RIB_HEIGHT), y=-INNER_FIN_OFFSET, z=SHELL_T))
inner = s3d.join(inner, s3d.at(s3d.box("inner_fin", INNER_FIN_LEN, INNER_ARM_W, RIB_HEIGHT), x=INNER_FIN_OFFSET, z=SHELL_T))
inner = s3d.join(inner, s3d.at(s3d.box("inner_fin", INNER_FIN_LEN, INNER_ARM_W, RIB_HEIGHT), x=-INNER_FIN_OFFSET, z=SHELL_T))
body = s3d.cut(outer, inner)
s3d.hole(body, HOLE_D)

rib_n = s3d.at(s3d.box("rib", RIB_T, RIB_LEN, RIB_HEIGHT), y=RIB_OFFSET + RIB_LEN / 2, z=SHELL_T)
rib_s = s3d.at(s3d.box("rib", RIB_T, RIB_LEN, RIB_HEIGHT), y=-RIB_OFFSET - RIB_LEN / 2, z=SHELL_T)
rib_e = s3d.at(s3d.box("rib", RIB_LEN, RIB_T, RIB_HEIGHT), x=RIB_OFFSET + RIB_LEN / 2, z=SHELL_T)
rib_w = s3d.at(s3d.box("rib", RIB_LEN, RIB_T, RIB_HEIGHT), x=-RIB_OFFSET - RIB_LEN / 2, z=SHELL_T)
body = s3d.join(body, rib_n, rib_s, rib_e, rib_w)
s3d.chamfer(body, CHAM, edges="side")