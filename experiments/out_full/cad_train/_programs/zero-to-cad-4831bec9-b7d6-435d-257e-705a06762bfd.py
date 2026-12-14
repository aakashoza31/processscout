import sand3d as s3d

FOOT_MAJOR = 60.0
FOOT_MINOR = 30.0
HEAD_SIZE = 40.0
BODY_HEIGHT = 50.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 15.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0

body = s3d.loft("Lofted body",
    s3d.at(s3d.ellipse(FOOT_MAJOR, FOOT_MINOR), z=0),
    s3d.at(s3d.rect(HEAD_SIZE, HEAD_SIZE), z=BODY_HEIGHT))
body = s3d.at(body, x=-0.0754)
s3d.soften(body, FILLET_RADIUS, angle=30)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))