import sand3d as s3d

BASE_SIZE = 30.0
BASE_THICKNESS = 8.0
TOP_DIAMETER = 18.0
TOP_HEIGHT = 60.0

body = s3d.loft("loft_body",
    s3d.at(s3d.rect(BASE_SIZE, BASE_SIZE), z=0),
    s3d.at(s3d.circle(TOP_DIAMETER), z=TOP_HEIGHT - BASE_THICKNESS))