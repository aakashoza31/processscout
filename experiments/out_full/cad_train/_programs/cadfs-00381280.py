import sand3d as s3d

HEIGHT = 70
BASE_WIDTH = 100
BASE_DEPTH = 100
TOP_WIDTH = 57.73
TOP_DEPTH = 50
TOP_CENTER_Y = 0.0555

s3d.loft("Frustum", s3d.at(s3d.rect(BASE_WIDTH, BASE_DEPTH), z=0), s3d.at(s3d.rect(TOP_WIDTH, TOP_DEPTH), y=TOP_CENTER_Y, z=HEIGHT))