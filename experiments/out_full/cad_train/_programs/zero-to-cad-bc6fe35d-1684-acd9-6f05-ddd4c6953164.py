import sand3d as s3d
PROFILE_HEIGHT = 60.0
PROFILE_RADIUS = 30.0
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = 12.0
KEYWAY_LEN = 40.0
KEYWAY_OFFSET = 30.0
FILLET_RADIUS = 2.0
BOLT_HOLE_DIAMETER = 8.0
BOLT_HOLE_DEPTH = 30.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 8.0

profile = s3d.poly([(0, 0), (PROFILE_RADIUS, 0), s3d.arc(center=(PROFILE_RADIUS * 1.75, PROFILE_HEIGHT / 2), r=PROFILE_RADIUS * 1.25, start=233.13, end=126.87), (PROFILE_RADIUS, PROFILE_HEIGHT), (0, PROFILE_HEIGHT)])
body = s3d.revolve("Body", profile)
body = s3d.transform(body, rx=-90, y=-PROFILE_HEIGHT / 2, z=PROFILE_RADIUS)
keyway = s3d.extrude("keyway cutter", s3d.rect(KEYWAY_DEPTH, KEYWAY_LEN, r=FILLET_RADIUS), KEYWAY_WIDTH)
keyway = s3d.at(keyway, x=PROFILE_RADIUS - KEYWAY_DEPTH / 2, y=0, z=PROFILE_RADIUS)
body = s3d.cut(body, keyway)
s3d.hole(body, BOLT_HOLE_DIAMETER, on=(PROFILE_RADIUS - KEYWAY_DEPTH, 0, PROFILE_RADIUS), depth=None)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT)
rib = s3d.at(rib, x=PROFILE_RADIUS - RIB_HEIGHT / 2, y=-PROFILE_HEIGHT / 2 + PROFILE_HEIGHT * 0.3, z=0)
body = s3d.join(body, rib)