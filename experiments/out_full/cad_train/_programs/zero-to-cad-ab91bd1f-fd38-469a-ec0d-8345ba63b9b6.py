import sand3d as s3d

OUTER_DIAMETER = 80.0
BLOCK_HEIGHT = 40.0
BORE_DIAMETER = 30.0
GROOVE_DEPTH = 5.0
GROOVE_WIDTH = 2.0
GROOVE_POSITION = 0.6
CHAMFER_DIST = 2.0
RIB_COUNT = 4
RIB_THICKNESS = 4.0
KEY_WIDTH = 5.0
KEY_DEPTH = 12.0
KEY_CUT_DEPTH = 15.0
POCKET_DEPTH = 8.0

outer_radius = OUTER_DIAMETER / 2
bore_radius = BORE_DIAMETER / 2
groove_center_z = BLOCK_HEIGHT * GROOVE_POSITION
rib_width = outer_radius - bore_radius
rib_offset = bore_radius + rib_width / 2 - 1.0

part = s3d.revolve("Part", [(outer_radius, 0), (outer_radius, BLOCK_HEIGHT - CHAMFER_DIST), (outer_radius - CHAMFER_DIST, BLOCK_HEIGHT), (bore_radius + CHAMFER_DIST, BLOCK_HEIGHT), (bore_radius, BLOCK_HEIGHT - CHAMFER_DIST), (bore_radius, 0)])
groove_outer = s3d.cylinder("Groove outer cutter", OUTER_DIAMETER + OUTER_DIAMETER * 0.001, GROOVE_WIDTH)
groove_inner = s3d.cylinder("Groove inner cutter", OUTER_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH + OUTER_DIAMETER * 0.001)
groove = s3d.cut(groove_outer, groove_inner)
groove = s3d.at(groove, z=groove_center_z - GROOVE_WIDTH / 2)
s3d.cut(part, groove)
rib = s3d.box("Rib", rib_width, RIB_THICKNESS, BLOCK_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_offset), z=0)
s3d.join(part, ribs)
keyway = s3d.box("Keyway cutter", KEY_WIDTH, KEY_DEPTH, KEY_CUT_DEPTH + OUTER_DIAMETER)
keyway = s3d.at(keyway, x=bore_radius - KEY_WIDTH / 2, z=BLOCK_HEIGHT / 2 - (KEY_CUT_DEPTH + OUTER_DIAMETER) / 2)
s3d.cut(part, keyway)