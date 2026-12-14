import sand3d as s3d

OUTER_RADIUS = 40
THICKNESS = 8
BRACKET_HEIGHT = 60
GUIDE_START_Z = 20
HOLE_DIAMETER = 5
HOLE_COUNT = 8
POCKET_RADIUS = 10
POCKET_DEPTH = THICKNESS
FILLET_RADIUS = 2

bracket = s3d.cylinder("bracket", OUTER_RADIUS * 2, BRACKET_HEIGHT)
inner = s3d.at(s3d.cylinder("inner cutter", (OUTER_RADIUS - THICKNESS) * 2, BRACKET_HEIGHT - GUIDE_START_Z + THICKNESS), z=GUIDE_START_Z)
s3d.cut(bracket, inner)
pocket = s3d.at(s3d.cylinder("pocket cutter", POCKET_RADIUS * 2, POCKET_DEPTH), x=OUTER_RADIUS - POCKET_DEPTH / 2, z=BRACKET_HEIGHT / 2, ry=90)
s3d.cut(bracket, pocket)
s3d.soften(bracket, FILLET_RADIUS, angle=20)