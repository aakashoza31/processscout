import sand3d as s3d

BOTTOM_RADIUS = 27.0
TOP_HALF_WIDTH = 27.0
HEIGHT = 50.0
WALL_THICKNESS = 2.0

outer = s3d.loft("outer_shell", s3d.at(s3d.circle(BOTTOM_RADIUS * 2), z=0), s3d.at(s3d.rect(TOP_HALF_WIDTH * 2, TOP_HALF_WIDTH * 2), z=HEIGHT))
inner = s3d.loft("inner_void", s3d.at(s3d.circle((BOTTOM_RADIUS - WALL_THICKNESS) * 2), z=WALL_THICKNESS), s3d.at(s3d.rect((TOP_HALF_WIDTH - WALL_THICKNESS) * 2, (TOP_HALF_WIDTH - WALL_THICKNESS) * 2), z=HEIGHT))
s3d.cut(outer, inner)