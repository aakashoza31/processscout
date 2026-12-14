import sand3d as s3d

CAP_HEIGHT = 30.0
CAP_OUTER_RADIUS = 20.0
WALL_THICKNESS = 4.0
KNURL_DEPTH = 1.5
KNURL_WIDTH = 3.0
KNURL_ANGLE_PITCH = 15.0
CHAMFER_SIZE = 2.0
CENTRAL_HOLE_RADIUS = 3.0
MOUNT_HOLE_RADIUS = 2.0
MOUNT_HOLE_OFFSET = CAP_OUTER_RADIUS * 0.6

cap = s3d.at(s3d.cylinder("cap", CAP_OUTER_RADIUS * 2, CAP_HEIGHT), z=CAP_HEIGHT / 2)
cap = s3d.chamfer(cap, CHAMFER_SIZE, edges="top bottom")
cavity = s3d.at(s3d.cylinder("cavity", 2 * (CAP_OUTER_RADIUS - WALL_THICKNESS), CAP_HEIGHT + 2 * CHAMFER_SIZE + 30.0), z=CAP_HEIGHT / 2)
cap = s3d.cut(cap, cavity)
rib = s3d.box("rib", KNURL_DEPTH, KNURL_WIDTH, CAP_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(int(360 / KNURL_ANGLE_PITCH), CAP_OUTER_RADIUS - KNURL_DEPTH / 2))
cap = s3d.join(cap, ribs)