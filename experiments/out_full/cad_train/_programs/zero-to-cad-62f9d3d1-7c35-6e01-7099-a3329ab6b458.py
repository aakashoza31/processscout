import sand3d as s3d

OUTER_RIM_RADIUS = 45.0
INNER_RIM_RADIUS = 25.0
HUB_RADIUS = 20.0
BORE_RADIUS = 10.0
PULLEY_WIDTH = 15.0
SPLIT_GAP_WIDTH = 4.0
KEYSLOT_WIDTH = 6.0
KEYSLOT_DEPTH = 8.0
CHAMFER_SIZE = 0.5

pulley = s3d.cylinder("Pulley", 2 * OUTER_RIM_RADIUS, PULLEY_WIDTH)
pulley = s3d.hole(pulley, 2 * BORE_RADIUS)
split_cutter = s3d.at(s3d.box("Split cutter", SPLIT_GAP_WIDTH + PULLEY_WIDTH * 0.1, 2 * OUTER_RIM_RADIUS, PULLEY_WIDTH * 1.2), x=OUTER_RIM_RADIUS - SPLIT_GAP_WIDTH / 2 + PULLEY_WIDTH * 0.1 / 2)
pulley = s3d.cut(pulley, split_cutter)
keyslot_cutter = s3d.at(s3d.box("Keyslot cutter", KEYSLOT_WIDTH, KEYSLOT_DEPTH, PULLEY_WIDTH * 1.2), y=HUB_RADIUS)
pulley = s3d.cut(pulley, keyslot_cutter)
pulley = s3d.chamfer(pulley, CHAMFER_SIZE, angle=30)
