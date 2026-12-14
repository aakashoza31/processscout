import sand3d as s3d

BASE_RADIUS = 47.5
BASE_HEIGHT = 1.0
OUTER_RADIUS = 47.5
RIM_INNER_RADIUS = 46.5
RIM_HEIGHT = 4.0
HUB_OUTER_RADIUS = 21.25
HUB_INNER_RADIUS = 20.25
HUB_HEIGHT = 5.0
CENTER_HOLE_RADIUS = 5.0
SATELLITE_HOLE_RADIUS = 3.5
SATELLITE_HOLE_CIRCLE_RADIUS = 10.0
SATELLITE_HOLE_COUNT = 6
MOUNT_HOLE_RADIUS = 1.5
MOUNT_HOLE_OFFSET = 34.0
CUT_DEPTH = 25.0

plate = s3d.extrude("Parametric circular plate", s3d.circle(2 * BASE_RADIUS), BASE_HEIGHT)
rim = s3d.extrude("rim", s3d.circle(2 * OUTER_RADIUS), RIM_HEIGHT)
rim = s3d.at(rim, z=BASE_HEIGHT)
rim = s3d.cut(rim, s3d.at(s3d.cylinder("rim opening", 2 * RIM_INNER_RADIUS, RIM_HEIGHT + 2.0), z=BASE_HEIGHT - 1.0))
s3d.join(plate, rim)
hub = s3d.extrude("hub", s3d.circle(2 * HUB_OUTER_RADIUS), HUB_HEIGHT)
hub = s3d.at(hub, z=BASE_HEIGHT)
hub = s3d.cut(hub, s3d.at(s3d.cylinder("hub opening", 2 * HUB_INNER_RADIUS, HUB_HEIGHT + 2.0), z=BASE_HEIGHT - 1.0))
s3d.join(plate, hub)
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)
s3d.hole(plate, 2 * SATELLITE_HOLE_RADIUS, on=s3d.ring(SATELLITE_HOLE_COUNT, SATELLITE_HOLE_CIRCLE_RADIUS))
s3d.hole(plate, 2 * MOUNT_HOLE_RADIUS, on=s3d.grid(2, 1, 2 * MOUNT_HOLE_OFFSET))