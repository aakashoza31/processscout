import sand3d as s3d
OUTER_DIAMETER = 80
HUB_LENGTH = 30
FLANGE_THICKNESS = 5
SHOULDER_DIAMETER = 40
SHOULDER_LENGTH = 10
THROUGH_HOLE_DIAMETER = 20
KNURL_PITCH = 6
KNURL_COUNT = 60
KNURL_WIDTH = 2
KNURL_DEPTH = 3
MOUNT_HOLE_DIAMETER = 5
MOUNT_SPACING = 30
hub = s3d.extrude("hub", s3d.circle(OUTER_DIAMETER), HUB_LENGTH)
shoulder = s3d.at(s3d.extrude("shoulder", s3d.circle(SHOULDER_DIAMETER), SHOULDER_LENGTH), z=HUB_LENGTH)
flange = s3d.at(s3d.extrude("flange", s3d.circle(OUTER_DIAMETER), FLANGE_THICKNESS), z=HUB_LENGTH + SHOULDER_LENGTH)
s3d.join(hub, shoulder, flange)
s3d.hole(hub, THROUGH_HOLE_DIAMETER)
s3d.hole(hub, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_SPACING).move(z=HUB_LENGTH + SHOULDER_LENGTH))
slot = s3d.extrude("knurl slot", s3d.rect(KNURL_DEPTH, KNURL_WIDTH), HUB_LENGTH + 0.2)
s3d.cut(hub, s3d.at(slot, on=s3d.ring(KNURL_COUNT, OUTER_DIAMETER / 2 - KNURL_DEPTH / 2)))