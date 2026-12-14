import sand3d as s3d
DISK_RADIUS = 75.0
PLATE_DEPTH = 2.0
SECOND_CENTER_Y = -2.0
SECOND_CENTER_Z = 74.97
first = s3d.at(s3d.cylinder("FrontExtrusion", 2 * DISK_RADIUS, PLATE_DEPTH), rx=90, y=PLATE_DEPTH / 2, z=0)
second = s3d.at(s3d.cylinder("RightExtrusion", 2 * DISK_RADIUS, PLATE_DEPTH), ry=90, x=PLATE_DEPTH / 2, y=SECOND_CENTER_Y, z=SECOND_CENTER_Z)
shape = s3d.join(first, second)
s3d.transform(shape, z=DISK_RADIUS + PLATE_DEPTH / 2)