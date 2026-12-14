import sand3d as s3d

BRACKET_LEN = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 10.0
EDGE_CHAMFER = 0.5
RIB_HEIGHT = 6.0
RIB_WIDTH = 5.0
RIB_SPACING = 10.0
RIB_MARGIN = 5.0
SCALLOP_RADIUS = 2.0
SCALLOP_SPACING = 6.0
SCALLOP_DEPTH = 3.0
RELIEF_SLOT_WIDTH = 12.0
RELIEF_SLOT_DEPTH = 4.0
RELIEF_SLOT_OFFSET_X = -15.0
BLIND_HOLE_DIAMETER = 5.0
BLIND_HOLE_DEPTH = 6.0
BLIND_HOLE_OFFSET_X = 20.0

base = s3d.box("result", BRACKET_LEN, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER)
usable_width = BRACKET_WIDTH - 2 * RIB_MARGIN
rib_count = int((usable_width + RIB_SPACING) // RIB_SPACING)
actual_spacing = (usable_width - RIB_WIDTH) / (rib_count - 1) if rib_count > 1 else 0
rib_len = BRACKET_LEN - 2 * RIB_MARGIN
rib_y = [-BRACKET_WIDTH / 2 + RIB_MARGIN + i * actual_spacing for i in range(rib_count)]
ribs = [s3d.at(s3d.box("rib", rib_len, RIB_WIDTH, RIB_HEIGHT), y=y, z=BRACKET_THICKNESS / 2) for y in rib_y]
s3d.join(base, ribs)
hole_x = -BRACKET_LEN / 2 + BLIND_HOLE_OFFSET_X
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((hole_x, 0, BRACKET_THICKNESS)))
scallop_count = int((rib_len - SCALLOP_SPACING) // SCALLOP_SPACING)
scallops = s3d.at(s3d.cylinder("scallop cutter", SCALLOP_RADIUS * 2, SCALLOP_DEPTH), on=s3d.grid(scallop_count, rib_count, SCALLOP_SPACING, actual_spacing).move(x=-SCALLOP_SPACING / 2 - (rib_len - SCALLOP_SPACING) / 2 + (scallop_count - 1) * SCALLOP_SPACING / 2, y=-RIB_WIDTH / 2))
s3d.transform(scallops, z=BRACKET_THICKNESS / 2 + RIB_HEIGHT - SCALLOP_DEPTH)
s3d.cut(base, scallops)