import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
THICKNESS = 12.0
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 6.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS_OFFSET = 5.0
CHAMFER_DIST = 0.8

inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
inner_radius = inner_diameter / 2
ring = s3d.tube("ring", OUTER_DIAMETER, inner_diameter, THICKNESS)
groove_profile = s3d.circle(2 * (inner_radius + GROOVE_DEPTH))
groove_tool = s3d.extrude("groove tool", groove_profile, GROOVE_WIDTH)
groove_tool = s3d.at(groove_tool, z=THICKNESS / 2 - GROOVE_WIDTH / 2)
groove_core = s3d.cylinder("groove core", inner_diameter, GROOVE_WIDTH)
groove_core = s3d.at(groove_core, z=THICKNESS / 2 - GROOVE_WIDTH / 2)
groove_tool = s3d.cut(groove_tool, groove_core)
ring = s3d.cut(ring, groove_tool)
s3d.chamfer(ring, CHAMFER_DIST, edges="top bottom")