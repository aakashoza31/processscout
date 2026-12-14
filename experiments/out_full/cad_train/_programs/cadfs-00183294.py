import sand3d as s3d

OUTER_RADIUS = 30.0
RIM_INNER_RADIUS = 25.84
RIM_HEIGHT = 20.0
FLOOR_HEIGHT = 5.0
HUB_RADIUS = 8.25
BORE_RADIUS = 2.0
SPOKE_WIDTH = 1.93
SPOKE_COUNT = 4
TAB_WIDTH = 3.0
TAB_DEPTH = 2.0
TAB_HEIGHT = 4.0

wheel = s3d.cylinder("Wheel", RIM_INNER_RADIUS * 2, FLOOR_HEIGHT)
rim = s3d.tube("Rim", OUTER_RADIUS * 2, RIM_INNER_RADIUS * 2, RIM_HEIGHT - FLOOR_HEIGHT)
rim = s3d.at(rim, z=FLOOR_HEIGHT)
s3d.join(wheel, rim)
hub = s3d.cylinder("Hub", HUB_RADIUS * 2, RIM_HEIGHT - FLOOR_HEIGHT)
hub = s3d.at(hub, z=FLOOR_HEIGHT)
s3d.join(wheel, hub)
spoke_length = RIM_INNER_RADIUS - HUB_RADIUS
spoke_center = (RIM_INNER_RADIUS + HUB_RADIUS) / 2
spoke = s3d.box("Spoke", spoke_length, SPOKE_WIDTH, RIM_HEIGHT - FLOOR_HEIGHT)
spoke = s3d.at(spoke, x=spoke_center, z=FLOOR_HEIGHT)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, 0, start=0))
s3d.join(wheel, spokes)
s3d.hole(wheel, BORE_RADIUS * 2)
tab = s3d.box("Tab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT)
tab = s3d.at(tab, x=RIM_INNER_RADIUS - 4.0, z=RIM_HEIGHT)
s3d.join(wheel, tab)