import sand3d as s3d

HEIGHT = 80
OUTER_RADIUS = 20
INNER_RADIUS = 12.5
BOTTOM_RADIUS = 14.5
TOP_RADIUS = 15
WALL = 2.5

profile = s3d.poly([(BOTTOM_RADIUS, 0), (15.2, 3), (16.5, 10), (18, 20), (19.2, 30), (OUTER_RADIUS, 40), (19.7, 50), (19, 60), (17.5, 70), (TOP_RADIUS, HEIGHT), (INNER_RADIUS, HEIGHT), (INNER_RADIUS, 3), (12, 0)])
vessel = s3d.revolve("vessel", profile)