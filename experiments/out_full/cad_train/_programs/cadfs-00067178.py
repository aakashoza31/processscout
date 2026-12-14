import sand3d as s3d

OUTER_RADIUS = 35
HOLE_RADIUS = 1.5875
HOLE_X = -0.125
HOLE_Y = 0.0627
THICKNESS = 3
SEGMENTS = 256

disk = s3d.cylinder("Disk", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(disk, HOLE_RADIUS * 2, on=(HOLE_X, HOLE_Y))