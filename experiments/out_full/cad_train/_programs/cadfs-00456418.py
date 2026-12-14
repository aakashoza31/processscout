import sand3d as s3d

PLATE_LENGTH = 60.0
PLATE_WIDTH = 35.0
PLATE_THICKNESS = 5.0
PLATE_EDGE_RADIUS = 1.5
POST_SPACING = 11.85
POST_RADIUS = 3.85
POST_HEIGHT = 20.0
POST_TOP_RADIUS = 2.0
POST_OVERLAP = 1.0
POST_COUNT = 2
BEVEL_SEGMENTS = 6

plate = s3d.at(s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=0)
s3d.fillet(plate, PLATE_EDGE_RADIUS, edges="all")

def post(x):
    shape = s3d.cylinder("Post", POST_RADIUS * 2, POST_HEIGHT + POST_OVERLAP)
    shape = s3d.at(shape, x=x, z=PLATE_THICKNESS - POST_OVERLAP)
    return s3d.fillet(shape, POST_TOP_RADIUS, edges="top")

posts = [post(-POST_SPACING), post(POST_SPACING)]
s3d.join(plate, posts)