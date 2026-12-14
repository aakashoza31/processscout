import sand3d as s3d

PULLEY_OUTER_DIA = 80
PULLEY_WIDTH = 20
GROOVE_WIDTH = 12
GROOVE_DEPTH = 8
HUB_DIA = 30
KEY_SLOT_WIDTH = 5
KEY_SLOT_DEPTH = 4
CHAMFER_SIZE = 2
HOLE_DIA = 5
HOLE_OFFSET = 12
FILLET_RADIUS = 1

outer_radius = PULLEY_OUTER_DIA / 2
hub_radius = HUB_DIA / 2
pulley = s3d.cylinder("Pulley", PULLEY_OUTER_DIA, PULLEY_WIDTH)
groove = s3d.at(s3d.box("Groove cutter", GROOVE_DEPTH, GROOVE_WIDTH, PULLEY_WIDTH + 2), x=outer_radius - GROOVE_DEPTH / 2, z=-1)
pulley = s3d.cut(pulley, groove)
key = s3d.at(s3d.box("Key slot", KEY_SLOT_DEPTH, KEY_SLOT_WIDTH, PULLEY_WIDTH + 2), x=hub_radius - KEY_SLOT_DEPTH / 2, z=-1)
pulley = s3d.cut(pulley, key)
s3d.hole(pulley, HOLE_DIA, on=[(-outer_radius + HOLE_OFFSET, 0), (outer_radius - HOLE_OFFSET, 0)])