import sand3d as s3d

PLATE_WIDTH = 150
PLATE_HEIGHT = 80
PLATE_THICKNESS = 15
POST_HEIGHT = 20
POST_DIAMETER = 15
POST_SPACING = 80

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
posts = s3d.at(s3d.cylinder("Post", POST_DIAMETER, POST_HEIGHT), on=s3d.grid(2, 1, POST_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, posts)