import sand3d as s3d

OUTER_RADIUS = 8.99
HOLE_RADIUS = 0.65
THICKNESS = 2.9
OFFSET = 25.0
SEGMENTS = 64

disk = s3d.cylinder("Disk", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(disk, HOLE_RADIUS * 2)
s3d.at(disk, z=OFFSET)
