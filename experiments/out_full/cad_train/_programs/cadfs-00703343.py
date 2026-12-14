import sand3d as s3d

PLATE_SIDE = 220.0
PLATE_THICKNESS = 5.0
CORNER_OFFSET = 104.5
POST_RADIUS = 1.5
POST_DEPTH = 15.0

plate = s3d.box("ParametricPlate", PLATE_SIDE, PLATE_SIDE, PLATE_THICKNESS)
plate = s3d.at(plate, z=25.0)
posts = s3d.at(s3d.cylinder("CornerPost", 2 * POST_RADIUS, POST_DEPTH + 0.2), on=s3d.grid(2, 2, 2 * CORNER_OFFSET, 2 * CORNER_OFFSET), z=10.0)
s3d.join(plate, posts)