import sand3d as s3d

OUTER_DIAMETER = 80.0
PULLEY_WIDTH = 15.0
HUB_DIAMETER = 30.0
SPLIT_GAP = 1.0
SPLIT_ANGLE = 10.0
BLIND_HOLE_DIA = 10.0
BLIND_HOLE_DEPTH = 8.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 4.0

pulley = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_WIDTH)
slot = s3d.at(s3d.box("split hub gap", SPLIT_GAP, HUB_DIAMETER + 2, PULLEY_WIDTH + 2), z=-1, rz=SPLIT_ANGLE / 2)
s3d.cut(pulley, slot)
bore = s3d.at(s3d.cylinder("blind bearing hole cutter", BLIND_HOLE_DIA, BLIND_HOLE_DEPTH), z=(PULLEY_WIDTH - BLIND_HOLE_DEPTH) / 2)
s3d.cut(pulley, bore)
s3d.hole(pulley, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, 2 * MOUNT_HOLE_OFFSET))
groove = s3d.at(s3d.box("rim groove cutter", GROOVE_DEPTH, PULLEY_WIDTH, GROOVE_WIDTH), x=OUTER_DIAMETER / 2 - GROOVE_DEPTH / 2, y=-PULLEY_WIDTH / 2, z=(PULLEY_WIDTH - GROOVE_WIDTH) / 2)
s3d.cut(pulley, groove)