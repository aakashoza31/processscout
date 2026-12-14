import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 20.0
MOUNT_WIDTH = 60.0
MOUNT_HEIGHT = 30.0
MOUNT_DEPTH = 15.0
SCALE_FACTOR = 0.6

loft = s3d.loft("Loft",
    s3d.at(s3d.circle(BASE_RADIUS * 2), on=s3d.Frame((0, 0, 0))),
    s3d.at(s3d.ellipse(BASE_RADIUS * SCALE_FACTOR * 2, BASE_RADIUS * SCALE_FACTOR * 0.8 * 2), on=s3d.Frame((0, 0, BASE_HEIGHT / 2))),
    s3d.at(s3d.rect(MOUNT_WIDTH * 0.5, MOUNT_HEIGHT * 0.5), on=s3d.Frame((0, 0, BASE_HEIGHT))),
    s3d.at(s3d.rect(MOUNT_WIDTH, MOUNT_HEIGHT), on=s3d.Frame((0, 0, BASE_HEIGHT + MOUNT_DEPTH))),
)