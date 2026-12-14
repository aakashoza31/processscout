import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
FILLET_RADIUS = 2.5
CHAMFER_DISTANCE = 1.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
GROOVE_POSITION = 0.6 * CAP_HEIGHT
SNAP_RIDGE_HEIGHT = 2.5
RELIEF_DIAMETER = 30.0
RELIEF_DEPTH = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0

outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
groove_radius = outer_radius - WALL_THICKNESS / 2
groove_inner_radius = groove_radius - GROOVE_DEPTH / 2
groove_outer_radius = groove_radius + GROOVE_DEPTH / 2
cavity_height = CAP_HEIGHT - SNAP_RIDGE_HEIGHT

body = s3d.cylinder("Cap", CAP_OUTER_DIAMETER, CAP_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top")
cavity = s3d.cylinder("Interior cutter", inner_radius * 2, cavity_height + WALL_THICKNESS)
cavity = s3d.at(cavity, z=-WALL_THICKNESS)
s3d.cut(body, cavity)
groove = s3d.tube("Groove cutter", groove_outer_radius * 2, groove_inner_radius * 2, GROOVE_WIDTH)
groove = s3d.at(groove, z=GROOVE_POSITION - GROOVE_WIDTH / 2)
s3d.cut(body, groove)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))