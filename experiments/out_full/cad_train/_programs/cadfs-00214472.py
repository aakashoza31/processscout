import sand3d as s3d

HEIGHT = 34.32
SHOULDER_HEIGHT = 9.01
BOTTOM_RADIUS = 10.65
TOP_RADIUS = 14.84

profile = [(0, 0), (BOTTOM_RADIUS, 0), (BOTTOM_RADIUS, SHOULDER_HEIGHT), (TOP_RADIUS, HEIGHT), (0, HEIGHT)]
part = s3d.revolve("RevolvedProfile", profile)
part = s3d.transform(part, rx=-90)