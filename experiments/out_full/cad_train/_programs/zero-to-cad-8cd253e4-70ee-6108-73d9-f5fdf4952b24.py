import sand3d as s3d

OUTER_DIAMETER = 60.0
THICKNESS = 15.0
INNER_DIAMETER = 10.0
COUNTERBORE_DIAMETER = 14.0
COUNTERBORE_DEPTH = 2.5
CHAMFER_DIST = 1.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
POCKET_DEPTH = 3.0
POCKET_WIDTH = 2.0
POCKET_SPACING = 12.0

body = s3d.extrude("HexBody", s3d.polygon(6, OUTER_DIAMETER), THICKNESS)
s3d.chamfer(body, CHAMFER_DIST)
s3d.hole(body, INNER_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
slot = s3d.extrude("Alignment slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS)
s3d.cut(body, slot)
pocket_count = int(OUTER_DIAMETER // POCKET_SPACING)
pockets = s3d.extrude("Pocket", s3d.rect(POCKET_WIDTH, POCKET_WIDTH), POCKET_DEPTH)
pockets = s3d.at(pockets, z=THICKNESS - POCKET_DEPTH)
s3d.cut(body, s3d.at(pockets, on=s3d.grid(pocket_count, pocket_count, POCKET_SPACING, POCKET_SPACING)))