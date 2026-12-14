import sand3d as s3d

JAW_WIDTH = 80.0
JAW_HEIGHT = 30.0
JAW_THICKNESS = 12.0
TOP_FILLET_RADIUS = 5.0
CHAMFER_DIST = 1.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 6.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 8.0
BLIND_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 20.0
RIB_OFFSET = 10.0

jaw = s3d.box("Jaw", JAW_WIDTH, JAW_HEIGHT, JAW_THICKNESS)
jaw = s3d.at(jaw, z=JAW_HEIGHT / 3)
s3d.fillet(jaw, TOP_FILLET_RADIUS, edges="top")
s3d.chamfer(jaw, CHAMFER_DIST, edges="bottom")
rib_length = JAW_WIDTH - 2 * RIB_OFFSET
rib = s3d.box("Rib", rib_length, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=RIB_OFFSET + rib_length / 2, z=0)
rib_mirror = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(jaw, rib, rib_mirror)
s3d.pocket(jaw, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH)
s3d.hole(jaw, BLIND_HOLE_DIAMETER, on=(BLIND_HOLE_OFFSET_X, 0), depth=BLIND_HOLE_DEPTH)
s3d.hole(jaw, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))