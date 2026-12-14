import sand3d as s3d

WIDTH = 40.0
DEPTH = 30.0
BASE_THICKNESS = 5.0
DOME_RADIUS = 12.0
DOME_HEIGHT = 6.0
POST_DIAMETER = 6.0
POST_HEIGHT = 8.0
SNAP_THICKNESS = 2.0
SNAP_WIDTH = 10.0
CHAMFER = 0.8
RIB_THICKNESS = 2.0
RIB_SPACING = 8.0
RIB_HEIGHT = 3.0

base = s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), BASE_THICKNESS)
rib_length = DEPTH - 2 * RIB_SPACING
rib_x = WIDTH / 2 - RIB_THICKNESS / 2 - RIB_SPACING
rib = s3d.box("Rib", RIB_THICKNESS, rib_length, RIB_HEIGHT)
s3d.join(base, s3d.at(s3d.copy(rib), x=-rib_x, z=BASE_THICKNESS / 2 - RIB_HEIGHT / 2), s3d.at(rib, x=rib_x, z=BASE_THICKNESS / 2 - RIB_HEIGHT / 2))
dome = s3d.extrude("Dome", s3d.circle(DOME_RADIUS * 2), DOME_HEIGHT - CHAMFER / 2)
dome = s3d.chamfer(dome, CHAMFER / 2, edges="top")
s3d.join(base, s3d.at(dome, z=BASE_THICKNESS))
post = s3d.cylinder("Post", POST_DIAMETER, POST_HEIGHT)
s3d.join(base, s3d.at(post, z=BASE_THICKNESS))
snap = s3d.extrude("Snap", s3d.rect(SNAP_WIDTH, SNAP_THICKNESS), SNAP_THICKNESS - CHAMFER / 2)
snap = s3d.chamfer(snap, CHAMFER / 2, edges="top")
s3d.join(base, s3d.at(snap, z=BASE_THICKNESS + POST_HEIGHT))