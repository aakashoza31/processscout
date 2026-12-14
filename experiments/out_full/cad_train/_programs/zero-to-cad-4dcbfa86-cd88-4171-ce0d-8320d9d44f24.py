import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 3.0
CAP_HEIGHT = 30.0
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 12.0
RIB_RADIUS = 2.0
RIB_COUNT = 8
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 20.0

inner_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS
inner_cavity_height = CAP_HEIGHT - 2 * WALL_THICKNESS
cap = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.chamfer(cap, CHAMFER_SIZE, edges="top", angle=30)
cavity = s3d.at(s3d.cylinder("cavity", 2 * inner_radius, inner_cavity_height), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
rib = s3d.cylinder("rib", 2 * RIB_RADIUS, CAP_HEIGHT - WALL_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, inner_radius - RIB_RADIUS))
s3d.join(cap, ribs)
s3d.hole(cap, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, csk=(BLIND_HOLE_DIAMETER + 2 * CHAMFER_SIZE, 45))
s3d.hole(cap, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))