import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_HEIGHT = 10.0
GUIDE_DIAMETER = 20.0
GUIDE_HEIGHT = 30.0
TAPER_HEIGHT = 20.0
TIP_RADIUS = 0.5
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_MARGIN = 8.0
VENT_HOLE_DIA = 3.0
VENT_SPACING = 15.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_HEIGHT)
guide = s3d.at(s3d.cylinder("guide", GUIDE_DIAMETER, GUIDE_HEIGHT), z=BASE_HEIGHT)
frustum = s3d.at(s3d.cone("frustum", 2 * TAPER_HEIGHT, TIP_RADIUS, d2=GUIDE_DIAMETER), z=BASE_HEIGHT + GUIDE_HEIGHT)
s3d.join(base, guide, frustum)
mount_x = BASE_LENGTH / 2 - MOUNT_MARGIN - MOUNT_HOLE_DIA / 2
mount_y = BASE_WIDTH / 2 - MOUNT_MARGIN - MOUNT_HOLE_DIA / 2
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y))