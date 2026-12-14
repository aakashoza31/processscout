import sand3d as s3d

BASE_RADIUS = 50
LOFT_HEIGHT = 100
TOP_WIDTH = 100
TOP_THICKNESS = 0.1

bottom = s3d.circle(BASE_RADIUS * 2)
top = s3d.rect(TOP_WIDTH, TOP_THICKNESS)
solid = s3d.loft("LoftSolid", s3d.at(bottom, z=0), s3d.at(top, z=LOFT_HEIGHT))