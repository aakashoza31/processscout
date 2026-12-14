import sand3d as s3d

BASE_RADIUS = 145.96
HEIGHT = 100.0
TOP_HALF_WIDTH = 60.98
TOP_HALF_DEPTH = 66.84
WALL_THICKNESS = 2.5

outer = s3d.loft("outer", s3d.at(s3d.circle(BASE_RADIUS * 2), z=0), s3d.at(s3d.rect(TOP_HALF_WIDTH * 2, TOP_HALF_DEPTH * 2), z=HEIGHT))
inner = s3d.loft("inner", s3d.at(s3d.circle((BASE_RADIUS - WALL_THICKNESS) * 2), z=0), s3d.at(s3d.rect((TOP_HALF_WIDTH - WALL_THICKNESS) * 2, (TOP_HALF_DEPTH - WALL_THICKNESS) * 2), z=HEIGHT))
s3d.cut(outer, inner)