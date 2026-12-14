import sand3d as s3d

DISK_RADIUS = 10
DISK_DEPTH = 4
ROD_RADIUS = 2
ROD_LENGTH = 50

disk = s3d.cylinder("disk", DISK_RADIUS * 2, DISK_DEPTH)
rod = s3d.at(s3d.cylinder("rod", ROD_RADIUS * 2, ROD_LENGTH), z=DISK_DEPTH)
s3d.join(disk, rod)