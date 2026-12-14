import sand3d as s3d
CAP_OUTER_DIA = 80.0
WALL_THICKNESS = 5.0
CAP_HEIGHT = 30.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
MOUNT_HOLE_DIA = 8.0
COUNTERSINK_ANGLE = 82
MOUNT_HOLE_DEPTH = CAP_HEIGHT
CHAMFER_SIZE = 0.5

inner_radius = CAP_OUTER_DIA / 2 - WALL_THICKNESS
cap = s3d.at(s3d.extrude("cap", s3d.circle(CAP_OUTER_DIA), CAP_HEIGHT), z=2 * WALL_THICKNESS)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, CAP_HEIGHT), z=3 * WALL_THICKNESS)
s3d.cut(cap, cavity)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, CAP_HEIGHT - 2 * WALL_THICKNESS), x=inner_radius - RIB_THICKNESS / 2)
s3d.join(cap, rib)
s3d.hole(cap, MOUNT_HOLE_DIA, depth=MOUNT_HOLE_DEPTH, on=cap.face("top"))
s3d.chamfer(cap, CHAMFER_SIZE, edges="side")