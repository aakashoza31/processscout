import sand3d as s3d

DISC_OUTER_RADIUS = 40
DISC_THICKNESS = 10
GROOVE_WIDTH = 5
GROOVE_DEPTH = 2
BLIND_HOLE_RADIUS = 10
BLIND_HOLE_DEPTH = 6
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 2

disc = s3d.cylinder("Disc", DISC_OUTER_RADIUS * 2, DISC_THICKNESS)
groove_tool = s3d.at(s3d.tube("Outer groove cutter", DISC_OUTER_RADIUS * 2, (DISC_OUTER_RADIUS - GROOVE_WIDTH) * 2, GROOVE_DEPTH + DISC_THICKNESS), z=GROOVE_DEPTH)
s3d.cut(disc, groove_tool)
s3d.hole(disc, BLIND_HOLE_RADIUS * 2, depth=BLIND_HOLE_DEPTH, on=disc.face("top"))
slot = s3d.extrude("Split slot cutter", s3d.rect(SLOT_WIDTH, DISC_OUTER_RADIUS * 4), DISC_THICKNESS / 2)
s3d.cut(disc, s3d.at(slot, z=DISC_THICKNESS / 4))