import sand3d as s3d

BLADE_DEPTH = 15.24
BLADE_COUNT = 12
BLADE_HOLE_RADIUS = 3.937
BLADE_HOLE_X = 30.63
BLADE_HOLE_Y = 21.47
HUB_INNER_RADIUS = 1.651
HUB_OUTER_RADIUS = 5.715
RIM_INNER_RADIUS = 49.39
RIM_OUTER_RADIUS = 53.975

blade = s3d.extrude("blade", s3d.spline([(0, 3.74), (19.91, 14.16), (32.83, 42.51), (32.62, 12.71)], closed=True), BLADE_DEPTH)
s3d.hole(blade, 2 * BLADE_HOLE_RADIUS, on=(BLADE_HOLE_X, BLADE_HOLE_Y))
blades = s3d.at(s3d.copy(blade), on=s3d.ring(BLADE_COUNT, 0))
s3d.delete(blade)
hub = s3d.extrude("hub", s3d.circle(2 * HUB_OUTER_RADIUS), BLADE_DEPTH)
s3d.hole(hub, 2 * HUB_INNER_RADIUS)
rim = s3d.extrude("rim", s3d.circle(2 * RIM_OUTER_RADIUS), BLADE_DEPTH)
s3d.hole(rim, 2 * RIM_INNER_RADIUS)
s3d.at(blades, z=BLADE_DEPTH / 2)
s3d.at(hub, z=BLADE_DEPTH / 2)
s3d.at(rim, z=BLADE_DEPTH / 2)
s3d.join(*blades, hub, rim)