import sand3d as s3d

OUTER_RADIUS = 762.0
INNER_RADIUS = 717.55
BODY_LENGTH = 1879.6
FRONT_PLATE_THICKNESS = 31.75
HUB_OUTER_RADIUS = 190.5
HUB_INNER_RADIUS = 101.6
HUB_DEPTH = 203.2
HOLE_RADIUS = 127.0
HOLE_PITCH_RADIUS = 457.2
SPOKE_WIDTH = 76.2
SPOKE_COUNT = 5
SEGMENT_COUNT = 96

body = s3d.tube("housing", OUTER_RADIUS * 2, INNER_RADIUS * 2, BODY_LENGTH)
plate = s3d.tube("front web", INNER_RADIUS * 2, HUB_OUTER_RADIUS * 2, FRONT_PLATE_THICKNESS)
hub = s3d.tube("hub", HUB_OUTER_RADIUS * 2, HUB_INNER_RADIUS * 2, HUB_DEPTH)
s3d.join(body, s3d.at(plate, z=0), s3d.at(hub, z=0))
spoke_length = INNER_RADIUS - HUB_OUTER_RADIUS
spoke_center = (INNER_RADIUS + HUB_OUTER_RADIUS) / 2
spoke = s3d.extrude("spoke", s3d.rect(spoke_length, SPOKE_WIDTH), FRONT_PLATE_THICKNESS)
spokes = s3d.at(spoke, x=spoke_center, on=s3d.ring(SPOKE_COUNT, 0))
s3d.join(body, spokes)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.ring(SPOKE_COUNT, HOLE_PITCH_RADIUS))