import sand3d as s3d

COVER_RADIUS_OUTER = 45.0
COVER_THICKNESS = 5.0
CAVITY_RADIUS = 30.0
CAVITY_HEIGHT = 40.0
LIP_HEIGHT = 5.0
LIP_THICKNESS = 2.0
FILLET_RADIUS = 2.0
SNAP_RADIUS = 4.0
SNAP_HEIGHT = 3.0
RIB_DIA = 6.0
RIB_HEIGHT = 12.0
MOUNT_HOLE_DIA = 4.0
WALL_THICKNESS = COVER_RADIUS_OUTER - CAVITY_RADIUS

cover = s3d.revolve("cover", [(0, 0), (COVER_RADIUS_OUTER, 0), (COVER_RADIUS_OUTER, CAVITY_HEIGHT + LIP_HEIGHT), (CAVITY_RADIUS, CAVITY_HEIGHT + LIP_HEIGHT), (30.73, 44.88), (31.5, 44.0), (31.88, 42.5), (31.5, 41.0), (30.73, 40.12), (0, CAVITY_HEIGHT)])
snap = s3d.at(s3d.cylinder("snap", SNAP_RADIUS * 2, SNAP_HEIGHT), x=COVER_RADIUS_OUTER - SNAP_HEIGHT / 2, y=SNAP_HEIGHT, z=CAVITY_HEIGHT + LIP_HEIGHT / 2, rx=90)
s3d.join(cover, snap)
rib = s3d.at(s3d.cylinder("rib", RIB_DIA, RIB_HEIGHT), x=CAVITY_RADIUS - RIB_DIA / 2, y=RIB_HEIGHT, z=CAVITY_HEIGHT / 2, rx=90)
s3d.join(cover, rib)
hole_depth = WALL_THICKNESS * 2
hole_x = WALL_THICKNESS / 2
positive_hole = s3d.cylinder("positive_mount_hole", MOUNT_HOLE_DIA, hole_depth)
positive_hole = s3d.at(positive_hole, x=hole_x, y=hole_depth / 2, z=0, rx=90)
negative_hole = s3d.cylinder("negative_mount_hole", MOUNT_HOLE_DIA, hole_depth)
negative_hole = s3d.at(negative_hole, x=hole_x, y=-hole_depth / 2, z=0, rx=90)
s3d.cut(cover, positive_hole, negative_hole)