import sand3d as s3d

DISK_RADIUS = 60
ROD_RADIUS = 7.5
DISK_THICKNESS = 2
ROD_LENGTH = 200
OVERLAP = 0.01

lower_disk = s3d.cylinder("Lower disk", 2 * DISK_RADIUS, DISK_THICKNESS)
rod = s3d.at(s3d.cylinder("Connecting rod", 2 * ROD_RADIUS, ROD_LENGTH + 2 * OVERLAP), z=DISK_THICKNESS - OVERLAP)
upper_disk = s3d.at(s3d.cylinder("Upper disk", 2 * DISK_RADIUS, DISK_THICKNESS), z=DISK_THICKNESS + ROD_LENGTH)
s3d.join(lower_disk, rod, upper_disk)