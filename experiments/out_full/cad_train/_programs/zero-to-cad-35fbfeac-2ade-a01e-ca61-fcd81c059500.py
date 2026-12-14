import sand3d as s3d
OUTER_DIA = 80
INNER_DIA = 30
THICKNESS = 15
FILLET_RADIUS = 2
CHAMFER_SIZE = 1
KEY_WIDTH = 6
KEY_DEPTH = 4
KEY_LENGTH = 30
GROOVE1_RADIUS = 45
GROOVE1_WIDTH = 2
GROOVE2_RADIUS = 55
GROOVE2_WIDTH = 2

outer_radius = OUTER_DIA / 2
inner_radius = INNER_DIA / 2
profile = [(outer_radius, FILLET_RADIUS), (outer_radius, THICKNESS - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, THICKNESS), (inner_radius + CHAMFER_SIZE, THICKNESS), (inner_radius, THICKNESS - CHAMFER_SIZE), (inner_radius, FILLET_RADIUS), (inner_radius + FILLET_RADIUS, FILLET_RADIUS), (inner_radius, 0), (outer_radius - FILLET_RADIUS, 0), (outer_radius, FILLET_RADIUS)]
base = s3d.revolve("AnnularDisc", profile)
key_cutter = s3d.at(s3d.box("KeywayCutter", KEY_DEPTH, KEY_WIDTH, THICKNESS * 2), x=OUTER_DIA / 2 - KEY_DEPTH / 2, z=-THICKNESS / 2)
s3d.cut(base, key_cutter)