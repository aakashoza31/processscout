import sand3d as s3d

RIM_OUTER_RADIUS = 59
RIM_INNER_RADIUS = 49
WHEEL_DEPTH = 50
WEB_THICKNESS = 8
WEB_Z = (WHEEL_DEPTH - WEB_THICKNESS) / 2
HUB_RADIUS = 12
HUB_DEPTH = 30
SPOKE_COUNT = 12
SPOKE_WIDTH = 6
SPOKE_OVERLAP = 1

rim = s3d.tube("Wheel", RIM_OUTER_RADIUS * 2, RIM_INNER_RADIUS * 2, WHEEL_DEPTH)
web = s3d.at(s3d.cylinder("web", (RIM_INNER_RADIUS + SPOKE_OVERLAP) * 2, WEB_THICKNESS), z=WEB_Z)
hub = s3d.at(s3d.cylinder("hub", HUB_RADIUS * 2, HUB_DEPTH), z=(WHEEL_DEPTH - HUB_DEPTH) / 2)
s3d.join(rim, web, hub)
spoke_inner_radius = HUB_RADIUS - SPOKE_OVERLAP
spoke_outer_radius = RIM_INNER_RADIUS + SPOKE_OVERLAP
spoke_length = spoke_outer_radius - spoke_inner_radius
spoke_center_radius = (spoke_inner_radius + spoke_outer_radius) / 2
spoke = s3d.at(s3d.box("spoke", spoke_length, SPOKE_WIDTH, WEB_THICKNESS), z=WEB_Z)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, spoke_center_radius))
s3d.join(rim, spokes)
s3d.hole(rim, 2 * 4.73, depth=HUB_DEPTH, on=(0, 0))