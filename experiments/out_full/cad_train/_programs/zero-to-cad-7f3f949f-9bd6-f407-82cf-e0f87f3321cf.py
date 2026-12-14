import sand3d as s3d

OUTER_RADIUS = 20
WALL_THICKNESS = 5
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
LENGTH = 60
RIB_THICKNESS = 2
RIB_DEPTH = 4
RIB_COUNT = 3
POCKET_RADIUS = INNER_RADIUS - 2
POCKET_DEPTH = 5
CHAMFER_DEPTH = 5
CHAMFER_RECESSION = 3
MOUNT_HOLE_DIAMETER = 5

body = s3d.cylinder("Main body", OUTER_RADIUS * 2, LENGTH)
s3d.hole(body, INNER_RADIUS * 2)
rib_center_radius = INNER_RADIUS - RIB_THICKNESS / 2
rib = s3d.box("Rib", RIB_THICKNESS, RIB_DEPTH, LENGTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(body, ribs)
side_hole = s3d.at(s3d.cylinder("Side hole", MOUNT_HOLE_DIAMETER, OUTER_RADIUS * 2), y=0, z=LENGTH / 2, rx=90)
s3d.cut(body, side_hole)
