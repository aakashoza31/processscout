import sand3d as s3d

OUTER_RADIUS = 64.0
INNER_RADIUS = 52.81
HUB_RADIUS = 21.32
THICKNESS = 20.0
VERTICAL_HALF_WIDTH = 8.18
VERTICAL_HALF_LENGTH = 52.73
HORIZONTAL_HALF_WIDTH = 7.23
HORIZONTAL_HALF_LENGTH = 52.99

wheel = s3d.extrude("wheel", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(wheel, 2 * INNER_RADIUS)
hub = s3d.extrude("hub", s3d.circle(2 * HUB_RADIUS), THICKNESS)
s3d.join(wheel, hub)
vertical_spoke = s3d.extrude("vertical spokes", s3d.rect(2 * VERTICAL_HALF_WIDTH, 2 * VERTICAL_HALF_LENGTH), THICKNESS)
s3d.join(wheel, vertical_spoke)
horizontal_spoke = s3d.extrude("horizontal spokes", s3d.rect(2 * HORIZONTAL_HALF_LENGTH, 2 * HORIZONTAL_HALF_WIDTH), THICKNESS)
s3d.join(wheel, horizontal_spoke)