import sand3d as s3d

OUTER_RADIUS = 47.25
INNER_RADIUS = 43.25
HUB_RADIUS = 15.75
BOLT_CIRCLE_RADIUS = 19.05
BOLT_HOLE_RADIUS = 3.5
SPOKE_HALF_WIDTH = 5.0
SPOKE_END = 42.96
MAIN_THICKNESS = 18.0
HUB_EXTENSION = 5.0
SEGMENT_COUNT = 128
BOLT_COUNT = 4

part = s3d.tube("rim", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, MAIN_THICKNESS)
horizontal_spoke = s3d.at(s3d.box("horizontal_spoke", 2 * SPOKE_END, 2 * SPOKE_HALF_WIDTH, MAIN_THICKNESS))
vertical_spoke = s3d.at(s3d.box("vertical_spoke", 2 * SPOKE_HALF_WIDTH, 2 * SPOKE_END, MAIN_THICKNESS))
s3d.join(part, horizontal_spoke, vertical_spoke)
hub = s3d.at(s3d.cylinder("hub", 2 * HUB_RADIUS, MAIN_THICKNESS + HUB_EXTENSION), z=-HUB_EXTENSION)
s3d.join(part, hub)
s3d.hole(part, 2 * BOLT_HOLE_RADIUS, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_RADIUS))