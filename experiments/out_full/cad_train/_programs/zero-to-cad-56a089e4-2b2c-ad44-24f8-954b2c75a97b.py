import sand3d as s3d
LENGTH = 80.0
WIDTH = 30.0
HEIGHT = 20.0
CHAMFER_DIST = 1.5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_EDGE = 5.0
block = s3d.box("Solid", LENGTH, HEIGHT, WIDTH)
s3d.hole(block, MOUNT_HOLE_DIA, on=[s3d.Frame((-LENGTH / 2 + MOUNT_HOLE_EDGE + MOUNT_HOLE_DIA / 2, 0, 0), normal=(0, 1, 0)), s3d.Frame((LENGTH / 2 - MOUNT_HOLE_EDGE - MOUNT_HOLE_DIA / 2, 0, 0), normal=(0, 1, 0))])
s3d.chamfer(block, CHAMFER_DIST, edges="side")