import sand3d as s3d
OUTER_RADIUS = 30.0
WALL_THICKNESS = 5.0
TUBE_LENGTH = 80.0
POLYGON_SIDES = 8
outer = s3d.extrude("outer", s3d.polygon(POLYGON_SIDES, OUTER_RADIUS), TUBE_LENGTH)
inner = s3d.extrude("inner", s3d.polygon(POLYGON_SIDES, OUTER_RADIUS - WALL_THICKNESS), TUBE_LENGTH)
s3d.cut(outer, inner)
