import sand3d as s3d

OUTER_RADIUS = 50.8
HOLE_RADIUS = 6.35
HOLE_OFFSET = 31.75
THICKNESS = 3.175

disk = s3d.cylinder("ExtrudedDisk", 2 * OUTER_RADIUS, THICKNESS)
s3d.hole(disk, 2 * HOLE_RADIUS, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])