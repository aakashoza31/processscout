import sand3d as s3d

PLATE_RADIUS = 571.5
PLATE_THICKNESS = 19.05
POST_RADIUS = 6.604
SYMMETRIC_DEPTH = 19.05
POST_EXTENSION = 6.35

plate = s3d.at(s3d.cylinder("Disk", PLATE_RADIUS * 2, PLATE_THICKNESS), z=0)
post = s3d.at(s3d.cylinder("Central post", POST_RADIUS * 2, SYMMETRIC_DEPTH + POST_EXTENSION), z=(SYMMETRIC_DEPTH / 2 + POST_EXTENSION) / 2)
s3d.join(plate, post)