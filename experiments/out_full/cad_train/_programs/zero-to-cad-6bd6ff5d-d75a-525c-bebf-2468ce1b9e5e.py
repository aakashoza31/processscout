import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 12.0
BLOCK_LENGTH = 50.0
FLANGE_THICKNESS = 10.0
FLANGE_RADIUS = 45.0
RACE_GROOVE_WIDTH = 8.0
RACE_GROOVE_DEPTH = 3.0
FILLET_RADIUS = 2.0

body = s3d.cylinder("body", OUTER_RADIUS * 2, BLOCK_LENGTH)
body = s3d.at(body, z=FLANGE_THICKNESS)
top_flange = s3d.at(s3d.cylinder("top flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=BLOCK_LENGTH + FLANGE_THICKNESS)
bottom_flange = s3d.cylinder("bottom flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
s3d.join(body, top_flange, bottom_flange)
s3d.hole(body, INNER_RADIUS * 2)
s3d.soften(body, FILLET_RADIUS, angle=30)
