import sand3d as s3d

PLATE_HALF = 1250
PLATE_THICKNESS = 50
POST_HEIGHT = 1800

plate = s3d.box("Plate", 2 * PLATE_HALF, 2 * PLATE_HALF, PLATE_THICKNESS)
posts = [
    s3d.at(s3d.box("Post 1", 900, 450, POST_HEIGHT), x=-800, y=1025, z=PLATE_THICKNESS),
    s3d.at(s3d.box("Post 2", 900, 450, POST_HEIGHT), x=150, y=1025, z=PLATE_THICKNESS),
    s3d.at(s3d.box("Post 3", 450, 900, POST_HEIGHT), x=1025, y=300, z=PLATE_THICKNESS),
    s3d.at(s3d.box("Post 4", 450, 900, POST_HEIGHT), x=1025, y=-650, z=PLATE_THICKNESS),
]
s3d.join(plate, posts)
