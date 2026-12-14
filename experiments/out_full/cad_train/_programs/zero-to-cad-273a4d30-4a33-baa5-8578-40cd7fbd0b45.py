import sand3d as s3d

OUTER_DIAMETER = 50
WALL_THICKNESS = 2
HEIGHT = 30
SIDE_COUNT = 6
BOTTOM_THICKNESS = WALL_THICKNESS

outer = s3d.extrude("hexagonal shell outer", s3d.polygon(SIDE_COUNT, OUTER_DIAMETER), HEIGHT)
inner_radius = (OUTER_DIAMETER / 2 * 0.866 - WALL_THICKNESS) / 0.866
inner = s3d.at(s3d.extrude("inner cavity", s3d.polygon(SIDE_COUNT, inner_radius * 2), HEIGHT - BOTTOM_THICKNESS), z=BOTTOM_THICKNESS)
s3d.cut(outer, inner)