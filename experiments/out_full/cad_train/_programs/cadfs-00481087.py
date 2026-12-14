import sand3d as s3d

OUTER_RADIUS = 125.0
INNER_SKETCH_RADIUS = 63.5
PLATE_THICKNESS = 3.2
POST_RADIUS = 7.5
POST_HEIGHT = 25.4

plate = s3d.extrude("plate", s3d.circle(OUTER_RADIUS * 2), PLATE_THICKNESS)
post = s3d.at(s3d.cylinder("post", POST_RADIUS * 2, POST_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, post)