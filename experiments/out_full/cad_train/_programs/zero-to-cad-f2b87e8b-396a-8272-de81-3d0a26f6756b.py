import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_HUB_RADIUS = 12.0
FRAME_WIDTH = 15.0
FRAME_HEIGHT = 20.0
MOUNT_HOLE_DIAMETER = 6.0
FILLET_RADIUS = 2.0

DISK_RADIUS = OUTER_RADIUS - FRAME_WIDTH / 2.0
DISK_BOTTOM = -FRAME_HEIGHT / 2.0
DISK_DEPTH = FRAME_HEIGHT

ring = s3d.at(s3d.tube("Part", DISK_RADIUS * 2, INNER_HUB_RADIUS * 2, DISK_DEPTH), z=DISK_BOTTOM)
hub = s3d.at(s3d.cylinder("Hub", INNER_HUB_RADIUS * 2, FRAME_HEIGHT), z=0)
s3d.fillet(hub, FILLET_RADIUS, edges="top")
s3d.join(ring, hub)
s3d.fillet(ring, FILLET_RADIUS, edges="bottom")
s3d.hole(ring, MOUNT_HOLE_DIAMETER, depth=FRAME_HEIGHT * 1.5, on=s3d.ring(4, DISK_RADIUS).move(z=0))