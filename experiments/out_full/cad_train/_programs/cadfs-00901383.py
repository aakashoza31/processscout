import sand3d as s3d

OUTER_RADIUS = 70
RIM_INNER_RADIUS = 65
HUB_RADIUS = 30
BORE_RADIUS = 4
SPOKE_WIDTH = 10
SPOKE_INNER_RADIUS = 25
SPOKE_OUTER_RADIUS = RIM_INNER_RADIUS
SPOKE_COUNT = 12
THICKNESS = 5
OFFSET = 25

wheel = s3d.extrude("wheel", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
opening = s3d.extrude("rim opening", s3d.circle(RIM_INNER_RADIUS * 2), THICKNESS + 2)
s3d.cut(wheel, opening)
hub = s3d.extrude("hub", s3d.circle(HUB_RADIUS * 2), THICKNESS)
s3d.join(wheel, hub)
spoke_length = SPOKE_OUTER_RADIUS - SPOKE_INNER_RADIUS
spoke_center_radius = (SPOKE_OUTER_RADIUS + SPOKE_INNER_RADIUS) / 2
spoke = s3d.extrude("spoke", s3d.rect(spoke_length, SPOKE_WIDTH), THICKNESS)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, spoke_center_radius))
s3d.join(wheel, spokes)
s3d.hole(wheel, BORE_RADIUS * 2)
