import sand3d as s3d

LENGTH = 146.0
WIDTH = 86.0
CORNER_RADIUS = 4.0
PLATE_THICKNESS = 2.5
LEG_DEPTH = 13.0
POST_RADIUS = 3.5
MOUNT_HOLE_RADIUS = 1.5
COUNTERBORE_RADIUS = 3.5
COUNTERBORE_DEPTH = 2.0
POST_X = 5.0
POST_Y = 5.0

part = s3d.at(s3d.extrude("ParametricPart", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS), z=LEG_DEPTH)
post_height = LEG_DEPTH + PLATE_THICKNESS
frames = s3d.grid(2, 2, LENGTH - 2 * POST_X, WIDTH - 2 * POST_Y)
posts = s3d.at(s3d.cylinder("post", POST_RADIUS * 2, post_height), on=frames)
part = s3d.join(part, posts)
s3d.hole(part, MOUNT_HOLE_RADIUS * 2, depth=post_height + 4.0, on=frames)
s3d.hole(part, MOUNT_HOLE_RADIUS * 2, cbore=(COUNTERBORE_RADIUS * 2, COUNTERBORE_DEPTH), on=frames.move(z=LEG_DEPTH + PLATE_THICKNESS))