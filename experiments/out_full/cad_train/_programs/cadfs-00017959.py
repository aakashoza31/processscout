import sand3d as s3d

OUTER_RADIUS = 45.72
WALL_THICKNESS = 1.27
FLOOR_THICKNESS = 1.27
TRAY_HEIGHT = 12.7
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
RIB_COUNT = 8
RIB_START_RADIUS = 6.35
RIB_END_RADIUS = 38.1
RIB_THICKNESS = 1.27
RIB_HEIGHT = 8.89
HUB_RADIUS = 6.35

tray = s3d.cylinder("Tray", OUTER_RADIUS * 2, TRAY_HEIGHT)
s3d.pocket(tray, s3d.circle(INNER_RADIUS * 2), depth=TRAY_HEIGHT - FLOOR_THICKNESS, on=tray.face("top"))
hub = s3d.at(s3d.cylinder("Hub", HUB_RADIUS * 2, RIB_HEIGHT), z=FLOOR_THICKNESS)
s3d.join(tray, hub)
rib_length = RIB_END_RADIUS - RIB_START_RADIUS
rib = s3d.at(s3d.box("Radial rib", rib_length, RIB_THICKNESS, RIB_HEIGHT), x=rib_length / 2, z=FLOOR_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, RIB_START_RADIUS))
s3d.join(tray, ribs)