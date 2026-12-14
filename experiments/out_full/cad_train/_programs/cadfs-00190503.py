import sand3d as s3d
INNER_RADIUS = 14
OUTER_RADIUS = 24
HEIGHT = 10
WALL_THICKNESS = 1.2
SEGMENTS = 128

outer = s3d.extrude("outer shell", s3d.circle(2 * OUTER_RADIUS), HEIGHT)
s3d.hole(outer, 2 * INNER_RADIUS)
s3d.pocket(outer, s3d.circle(2 * (OUTER_RADIUS - WALL_THICKNESS)), depth=HEIGHT - WALL_THICKNESS, on=outer.face("top"))
inner_wall = s3d.extrude("inner wall", s3d.circle(2 * (INNER_RADIUS + WALL_THICKNESS)), HEIGHT)
s3d.hole(inner_wall, 2 * INNER_RADIUS)
s3d.join(outer, inner_wall)
