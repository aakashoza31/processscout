import sand3d as s3d

OUTER_RADIUS = 12.875
THICKNESS = 3.5
LARGE_CHAMFER_WIDTH = 0.62
LARGE_CHAMFER_ANGLE = 30
SMALL_CHAMFER_WIDTH = 0.2
SMALL_CHAMFER_ANGLE = 70

disk = s3d.cylinder("Disk", OUTER_RADIUS * 2, THICKNESS)
s3d.chamfer(disk, LARGE_CHAMFER_WIDTH, edges=["top", "bottom"], angle=LARGE_CHAMFER_ANGLE)
s3d.chamfer(disk, SMALL_CHAMFER_WIDTH, edges=["top", "bottom"], angle=SMALL_CHAMFER_ANGLE)