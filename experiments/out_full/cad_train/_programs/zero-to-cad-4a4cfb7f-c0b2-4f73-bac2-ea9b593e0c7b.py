import sand3d as s3d

BASE_WIDTH = 80
BASE_LENGTH = 80
BASE_THICKNESS = 8
MOUNT_SPACING = 50
MOUNT_HOLE_DIAMETER = 5
STEM_RADIUS = 15
STEM_HEIGHT = 12
OFFSET = 8
THREAD_HOLE_DIAMETER = 6
TOP_CHAMFER = 1

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH), BASE_THICKNESS)
dome_profile = s3d.poly([
    (0, 0),
    (STEM_RADIUS, 0),
    (STEM_RADIUS, STEM_HEIGHT - TOP_CHAMFER),
    s3d.arc(center=(STEM_RADIUS, STEM_HEIGHT / 2), r=OFFSET, start=90, end=-90),
    (0, STEM_HEIGHT),
])
dome = s3d.revolve("dome", dome_profile)
dome = s3d.at(dome, z=BASE_THICKNESS)
s3d.join(base, dome)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_SPACING, MOUNT_SPACING))
s3d.hole(base, THREAD_HOLE_DIAMETER)