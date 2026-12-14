import sand3d as s3d

DISK_RADIUS = 38.1
DISK_DEPTH = 6.35
PIN_RADIUS = 3.175
PIN_DEPTH = 15.24

disk = s3d.cylinder("disk", 2 * DISK_RADIUS, DISK_DEPTH)
pin = s3d.at(s3d.cylinder("pin", 2 * PIN_RADIUS, PIN_DEPTH - DISK_DEPTH), z=DISK_DEPTH)
s3d.join(disk, pin)