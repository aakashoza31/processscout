import sand3d as s3d

DIAMETER = 12.7
THICKNESS = 3.81
FILLET_RADIUS = 0.254

disk = s3d.cylinder("FilletedDisk", DIAMETER, THICKNESS)
s3d.fillet(disk, FILLET_RADIUS)