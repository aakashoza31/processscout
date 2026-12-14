import sand3d as s3d

OUTER_WIDTH = 20.0
OUTER_HEIGHT = 12.0
WALL = 2.0
BEND_ANGLE = 45.0
RADIUS = 30.0

outer_profile = s3d.poly([(0, -OUTER_HEIGHT / 2), (RADIUS - OUTER_WIDTH / 2, -OUTER_HEIGHT / 2), (RADIUS + OUTER_WIDTH / 2, -OUTER_HEIGHT / 2), (RADIUS + OUTER_WIDTH / 2, OUTER_HEIGHT / 2), (RADIUS - OUTER_WIDTH / 2, OUTER_HEIGHT / 2), (0, OUTER_HEIGHT / 2)])
inner_profile = s3d.poly([(0, -(OUTER_HEIGHT - 2 * WALL) / 2), (RADIUS - (OUTER_WIDTH - 2 * WALL) / 2, -(OUTER_HEIGHT - 2 * WALL) / 2), (RADIUS + (OUTER_WIDTH - 2 * WALL) / 2, -(OUTER_HEIGHT - 2 * WALL) / 2), (RADIUS + (OUTER_WIDTH - 2 * WALL) / 2, (OUTER_HEIGHT - 2 * WALL) / 2), (RADIUS - (OUTER_WIDTH - 2 * WALL) / 2, (OUTER_HEIGHT - 2 * WALL) / 2), (0, (OUTER_HEIGHT - 2 * WALL) / 2)])
outer = s3d.revolve("Outer", outer_profile, angle=BEND_ANGLE)
inner = s3d.revolve("Inner", inner_profile, angle=BEND_ANGLE)
s3d.cut(outer, inner)
s3d.transform(outer, x=-RADIUS - OUTER_WIDTH / 2, rx=90)