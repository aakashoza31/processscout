import sand3d as s3d
OUTER_DIAMETER = 80.0
COVER_HEIGHT = 30.0
WALL_THICKNESS = 4.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
CHAMFER_DISTANCE = 2.0
SNAP_LATCH_WIDTH = 8.0
SNAP_LATCH_THICKNESS = 3.0
SNAP_LATCH_DEPTH = 4.0
shell = s3d.revolve("Shell", [(36.0, 0.0), (38.0, 0.0), (40.0, 2.0), (40.0, 20.0), (10.0, 20.0), (10.0, 30.0), (36.0, 30.0)])
shell = s3d.transform(shell, rx=-90)
latch = s3d.box("SnapLatch", SNAP_LATCH_WIDTH, SNAP_LATCH_THICKNESS, SNAP_LATCH_DEPTH)
latch = s3d.at(latch, x=38.0, y=15.0, z=2.0)
latch = s3d.chamfer(latch, 1.0, angle=30)
s3d.join(shell, latch)