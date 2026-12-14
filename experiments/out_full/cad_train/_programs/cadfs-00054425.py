import sand3d as s3d

OUTER_SIDE = 31.75
BODY_DEPTH = 25.4
POCKET_SIDE = 25.4
POCKET_DEPTH = 19.05
HOLE_DIAMETER = 3.175

body = s3d.box("Body", OUTER_SIDE, OUTER_SIDE, BODY_DEPTH)
pocket_offset = (POCKET_SIDE - OUTER_SIDE) / 2
pocket = s3d.at(s3d.box("pocket tool", POCKET_SIDE, POCKET_SIDE, POCKET_DEPTH), x=pocket_offset, y=pocket_offset, z=BODY_DEPTH - POCKET_DEPTH)
s3d.cut(body, pocket)
s3d.hole(body, HOLE_DIAMETER, on=(pocket_offset, pocket_offset))