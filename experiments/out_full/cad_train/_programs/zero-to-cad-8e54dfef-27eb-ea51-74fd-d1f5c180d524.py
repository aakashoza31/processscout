import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
LENGTH = 60.0
RIB_COUNT = 6
RIB_HEIGHT = 6.0
RIB_WIDTH = 10.0
CHAMFER_DIST = 3.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING = 30.0
KEYWAY_WIDTH = 12.0
KEYWAY_DEPTH = 8.0
KEYWAY_LENGTH = 20.0
outer_radius = OUTER_DIAMETER / 2
inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
inner_radius = inner_diameter / 2
body = s3d.tube("outer body", OUTER_DIAMETER, inner_diameter, LENGTH)
ribs = s3d.at(s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, LENGTH), on=s3d.ring(RIB_COUNT, inner_radius - RIB_HEIGHT / 2))
s3d.join(body, ribs)
keyway = s3d.box("keyway", KEYWAY_DEPTH, KEYWAY_LENGTH, KEYWAY_WIDTH)
keyway = s3d.at(keyway, x=LENGTH / 2, y=KEYWAY_LENGTH / 2, z=0, ry=90)
s3d.cut(body, keyway)