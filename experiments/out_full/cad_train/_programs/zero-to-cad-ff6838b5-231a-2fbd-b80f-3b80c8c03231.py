import sand3d as s3d

MAX_DIM = 100.0
HANDLE_LENGTH = 80.0
BODY_RADIUS = 10.0
RIB_HEIGHT = 3.0
RIB_LENGTH = 20.0
RIB_START = 30.0
BASE_RADIUS = 30.0
BASE_THICKNESS = 5.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0
BLIND_HOLE_DIA = 6.0
BLIND_HOLE_DEPTH = 15.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
s3d.hole(base, MOUNT_HOLE_DIA, on=[(-MOUNT_HOLE_OFFSET, 0), (MOUNT_HOLE_OFFSET, 0)])
body = s3d.cylinder("handle", BODY_RADIUS * 2, HANDLE_LENGTH)
s3d.fillet(body, FILLET_RADIUS, edges="top")
rib = s3d.at(s3d.cylinder("rib", (BODY_RADIUS + RIB_HEIGHT) * 2, RIB_LENGTH), z=RIB_START)
s3d.join(body, rib)
s3d.join(base, body)
s3d.hole(base, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((BODY_RADIUS + RIB_HEIGHT / 2, 0, HANDLE_LENGTH / 2), normal=(0, -1, 0)))