import sand3d as s3d

HEIGHT = 23.01
BOTTOM_RADIUS = 75.0
TOP_RADIUS = 54.0

s3d.revolve("RevolvedSolid", [(0, 0), (BOTTOM_RADIUS, 0), (TOP_RADIUS, HEIGHT), (0, HEIGHT)])