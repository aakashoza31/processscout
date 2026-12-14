import sand3d as s3d

RIM_RADIUS = 28.5
RIM_INNER_RADIUS = 27.0
SPOKE_WIDTH = 1.5
SPOKE_INNER_RADIUS = 4.8
WHEEL_THICKNESS = 1.5
HUB_OUTER_RADIUS = 5.1
HUB_INNER_RADIUS = 3.6
SPOKE_COUNT = 3
SPOKE_LENGTH = RIM_RADIUS - SPOKE_INNER_RADIUS
SPOKE_CENTER_RADIUS = (RIM_RADIUS + SPOKE_INNER_RADIUS) / 2

wheel = s3d.extrude("Wheel", s3d.circle(RIM_RADIUS * 2), WHEEL_THICKNESS)
s3d.hole(wheel, RIM_INNER_RADIUS * 2)
spoke = s3d.extrude("Spoke", s3d.rect(SPOKE_LENGTH, SPOKE_WIDTH), WHEEL_THICKNESS)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, SPOKE_CENTER_RADIUS, start=32))
s3d.join(wheel, spokes)
hub_profile = s3d.poly([s3d.arc(r=HUB_OUTER_RADIUS, start=27.5, end=332.5), s3d.arc(r=HUB_INNER_RADIUS, start=332.5, end=27.5)])
hub = s3d.extrude("Hub", hub_profile, WHEEL_THICKNESS)
s3d.join(wheel, hub)