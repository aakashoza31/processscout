import sand3d as s3d

MAX_DIM = 100.0
LEG_LENGTH = 40.0
LEG_WIDTH = 20.0
STRAP_THICKNESS = 10.0
CENTRAL_GAP = 30.0
KNURL_DIAMETER = 4.0
KNURL_DEPTH = 2.0
KNURL_SPACING = 8.0
CLEARANCE_HOLE_DIA = 6.0
CHAMFER_SIZE = 0.5
EDGE_CLEARANCE = 2.0

HALF_GAP = CENTRAL_GAP / 2
HALF_LEG = LEG_LENGTH + HALF_GAP
HALF_WIDTH = LEG_WIDTH / 2

part = s3d.extrude("cross_strap", s3d.poly([
    (HALF_GAP, HALF_WIDTH), (HALF_LEG, HALF_WIDTH), (HALF_LEG, -HALF_WIDTH), (HALF_GAP, -HALF_WIDTH),
    (HALF_GAP, -HALF_LEG), (-HALF_WIDTH, -HALF_LEG), (-HALF_WIDTH, -HALF_GAP), (-HALF_LEG, -HALF_GAP),
    (-HALF_LEG, HALF_GAP), (-HALF_WIDTH, HALF_GAP), (-HALF_WIDTH, HALF_LEG), (HALF_GAP, HALF_LEG),
]), STRAP_THICKNESS)

# Two long transverse bores intersect at the centre of the strap.
s3d.hole(part, CLEARANCE_HOLE_DIA, on=s3d.Frame((0, 0, STRAP_THICKNESS/2), normal=(1, 0, 0)))
s3d.hole(part, CLEARANCE_HOLE_DIA, on=s3d.Frame((0, 0, STRAP_THICKNESS/2), normal=(0, 1, 0)))

# Four terminal faces, with two rows across the width and two rows through thickness.
knurl = s3d.cylinder("knurl_tool", KNURL_DIAMETER, KNURL_DEPTH)
x_grid = s3d.grid(2, 2, KNURL_SPACING, KNURL_SPACING).move(y=0, z=STRAP_THICKNESS/2)
y_grid = s3d.grid(2, 2, KNURL_SPACING, KNURL_SPACING).move(x=0, z=STRAP_THICKNESS/2)
for_xp = s3d.at(s3d.copy(knurl), x=HALF_LEG-KNURL_DEPTH/2, ry=90, on=x_grid)
for_xm = s3d.at(s3d.copy(knurl), x=-HALF_LEG+KNURL_DEPTH/2, ry=90, on=x_grid)
for_yp = s3d.at(s3d.copy(knurl), y=HALF_LEG-KNURL_DEPTH/2, rx=90, on=y_grid)
for_ym = s3d.at(s3d.copy(knurl), y=-HALF_LEG+KNURL_DEPTH/2, rx=90, on=y_grid)
s3d.delete(knurl)
part = s3d.cut(part, for_xp, for_xm, for_yp, for_ym)
s3d.chamfer(part, CHAMFER_SIZE, angle=30)