import sand3d as s3d

BASE_RADIUS = 30
TOP_SQUARE_SIDE = 40
HEIGHT = 60

solid = s3d.loft("LoftedSolid", s3d.at(s3d.circle(BASE_RADIUS * 2), z=0), s3d.at(s3d.rect(TOP_SQUARE_SIDE, TOP_SQUARE_SIDE), z=HEIGHT))