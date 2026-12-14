import sand3d as s3d

STRAP_WIDTH = 80.0
STRAP_LENGTH = 30.0
THICKNESS = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
EDGE_MARGIN = 5.0
CHAMFER = 0.5
TAB_WIDTH = 12.0
TAB_DEPTH = 15.0
HOOK_RADIUS = 4.0
CUT_DEPTH = 2.5

base = s3d.extrude("Strap", s3d.rect(STRAP_WIDTH, STRAP_LENGTH, chamfer=CHAMFER), THICKNESS, both=True)
base = s3d.at(base, x=-THICKNESS / 2, z=TAB_DEPTH / 2)
hole_plane = s3d.Frame((-EDGE_MARGIN - THICKNESS / 2, 0, TAB_DEPTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
holes = s3d.grid(6, 1, HOLE_SPACING, on=hole_plane)
s3d.hole(base, HOLE_DIAMETER, on=holes)

tab = s3d.box("Hook tab", THICKNESS, TAB_WIDTH, TAB_DEPTH)
tab = s3d.at(tab, x=STRAP_WIDTH / 2, z=0)
s3d.join(base, tab)

hole_offset = TAB_DEPTH / 2 - HOOK_RADIUS - 1
cut_frame = s3d.Frame((STRAP_WIDTH / 2 + THICKNESS - (CUT_DEPTH + THICKNESS) / 2 - THICKNESS / 2, hole_offset, TAB_DEPTH / 2), normal=(1, 0, 0), up=(0, 1, 0))
s3d.hole(base, HOOK_RADIUS * 2, depth=CUT_DEPTH + THICKNESS, on=cut_frame)