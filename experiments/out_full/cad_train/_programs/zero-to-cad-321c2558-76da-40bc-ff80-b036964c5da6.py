import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_THICKNESS = 15.0
WALL_THICKNESS = 5.0
VENT_DIAMETER = 20.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_COUNT = 6
MOUNT_HOLE_RADIUS = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2

profile_points = [(-25, -20), (-5, -18), (10, -12), (20, -6), (25, 0), (20, 6), (10, 12), (-5, 18), (-25, 20)]
profile = s3d.poly([s3d.spline(profile_points), (-25, -20)])
cap = s3d.extrude("Cap", profile, CAP_THICKNESS)
s3d.hole(cap, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS).move(x=-35, y=-20))