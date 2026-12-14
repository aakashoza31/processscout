import sand3d as s3d
OUTER_RADIUS = 35.0012
RIM_INNER_RADIUS = 29.9974
HUB_RADIUS = 9.9949
BORE_RADIUS = 6.3373
BOLT_HOLE_RADIUS = 8.001
RIM_HEIGHT = 15.0114
WEB_HEIGHT = 10.16
HUB_HEIGHT = 19.5072
# Bolt-hole centres from the specified layout, rounded to 0.01 mm.
HOLE_CENTERS = [(-20.73, 0.0), (0.0, 20.50), (20.75, -0.05), (0.11, -20.86)]
rim = s3d.tube("rim", OUTER_RADIUS * 2, RIM_INNER_RADIUS * 2, RIM_HEIGHT)
web = s3d.cylinder("web", RIM_INNER_RADIUS * 2, WEB_HEIGHT)
hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
s3d.at(web, z=0)
s3d.at(hub, z=0)
s3d.join(rim, web, hub)
s3d.hole(rim, BOLT_HOLE_RADIUS * 2, on=HOLE_CENTERS)
s3d.hole(rim, BORE_RADIUS * 2)