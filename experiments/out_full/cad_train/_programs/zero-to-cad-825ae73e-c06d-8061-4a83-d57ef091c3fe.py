import sand3d as s3d

DIAMETER = 90.81
HEIGHT = 30.41
PROFILE = [(0, 0), (30, 0), (34, 0), (34, 14), (38, 14), (45, 19), (45, 25), (42, 29), (38, 30.41), (0, 30.41)]

body = s3d.revolve("body", PROFILE)
