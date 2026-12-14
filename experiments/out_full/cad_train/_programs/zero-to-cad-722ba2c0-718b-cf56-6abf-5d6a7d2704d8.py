import sand3d as s3d

OUTER_DIA = 60.0
SHAFT_DIA = 20.0
COLLAR_LEN = 30.0
GROOVE_RAD_DEPTH = 5.0
GROOVE_LEN = 8.0
CHAMFER_LEN = 2.3
SLOT_WIDTH = 4.0
SLOT_DEPTH = 3.0

r_outer = OUTER_DIA / 2
r_inner = SHAFT_DIA / 2
r_groove = r_outer - GROOVE_RAD_DEPTH
z_start = (COLLAR_LEN - GROOVE_LEN) / 2
z_groove_end = z_start + GROOVE_LEN
z_chamfer_start = COLLAR_LEN - CHAMFER_LEN
r_outer_chamfer = r_outer - CHAMFER_LEN
r_inner_chamfer = r_inner + CHAMFER_LEN

collar = s3d.revolve("collar", [
    (r_inner, 0),
    (r_outer, 0),
    (r_outer, z_start),
    (r_groove, z_start),
    (r_groove, z_groove_end),
    (r_outer, z_groove_end),
    (r_outer, z_chamfer_start),
    (r_outer_chamfer, COLLAR_LEN),
    (r_inner_chamfer, COLLAR_LEN),
    (r_inner, z_chamfer_start),
])
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, COLLAR_LEN, SLOT_DEPTH * 1.5), z=COLLAR_LEN - SLOT_DEPTH / 2)
s3d.cut(collar, slot)