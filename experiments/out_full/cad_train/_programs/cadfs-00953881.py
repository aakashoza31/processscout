import sand3d as s3d

DISK_RADIUS = 10
DISK_DEPTH = 2
DISK_OFFSET = 25
BORE_RADIUS = 1
BORE_DEPTH = 9
PLANE_LEG = 12.7

body = s3d.at(s3d.cylinder("Disk", 2 * DISK_RADIUS, DISK_DEPTH), z=DISK_OFFSET)
bore = s3d.at(s3d.cylinder("Bore", 2 * BORE_RADIUS, BORE_DEPTH), z=DISK_OFFSET + DISK_DEPTH / 2, rx=135, ry=45)
s3d.cut(body, bore)