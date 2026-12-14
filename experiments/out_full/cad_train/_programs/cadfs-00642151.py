import sand3d as s3d

WIDTH = 5.0
LENGTH = 40.0
THICKNESS = 5.0
CHAMFER_WIDTH = 1.0
HOLE_RADIUS = 0.747
HOLE_DEPTH = 12.5

bar = s3d.box("Chamfered bar", WIDTH, LENGTH, THICKNESS)
s3d.chamfer(bar, CHAMFER_WIDTH, edges="all")
s3d.hole(bar, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=[s3d.Frame((0, -LENGTH / 2, THICKNESS / 2), normal=(0, 1, 0)), s3d.Frame((0, LENGTH / 2, THICKNESS / 2), normal=(0, -1, 0))])