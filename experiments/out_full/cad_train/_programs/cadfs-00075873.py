import sand3d as s3d

DISK_RADIUS = 100
DISK_THICKNESS = 10
SHELF_DEPTH = 25
SHELF_OFFSET = 25
SHELF_Z_MIN = SHELF_OFFSET - SHELF_DEPTH / 2
SHELF_Z_MAX = SHELF_OFFSET + SHELF_DEPTH / 2
X_CENTRE = 12.5
Y_CENTRE = 47.5
Z_BASE = 100

disk = s3d.extrude("Disk", s3d.circle(2 * DISK_RADIUS), DISK_THICKNESS, both=True)
disk = s3d.at(disk, rx=90, x=-X_CENTRE, y=-Y_CENTRE, z=Z_BASE)
shelf = s3d.extrude("Shelf", s3d.poly([(0, 0), (-100, 0), (-100, 100), (125, 100), (125, 60)]), SHELF_Z_MAX - SHELF_Z_MIN)
shelf = s3d.at(shelf, x=-X_CENTRE, y=-Y_CENTRE, z=SHELF_Z_MIN + Z_BASE)
shape = s3d.join(disk, shelf)