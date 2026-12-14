import sand3d as s3d

ARM_WIDTH = 20.0
ARM_LENGTH = 30.0
POST_HEIGHT = 50.0
POST_BASE_RADIUS = 8.0
POST_TOP_RADIUS = 4.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 12.0
CHAMFER_DISTANCE = 0.5

offset = ARM_WIDTH / 2 + ARM_LENGTH / 2
half_width = ARM_WIDTH / 2
outer_extent = offset + ARM_LENGTH / 2
cross_outline = [(-half_width, -outer_extent), (half_width, -outer_extent), (half_width, -half_width), (outer_extent, -half_width), (outer_extent, half_width), (half_width, half_width), (half_width, outer_extent), (-half_width, outer_extent), (-half_width, half_width), (-outer_extent, half_width), (-outer_extent, -half_width), (-half_width, -half_width)]
cross = s3d.extrude("Cross", s3d.poly(cross_outline), POST_HEIGHT)
post = s3d.at(s3d.cone("Post", POST_BASE_RADIUS * 2, POST_HEIGHT, d2=POST_TOP_RADIUS * 2), z=POST_HEIGHT / 2)
s3d.join(cross, post)
s3d.hole(cross, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(4, offset).move(z=POST_HEIGHT))
s3d.chamfer(cross, CHAMFER_DISTANCE)