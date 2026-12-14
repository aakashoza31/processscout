import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 20.0
TOOTH_HEIGHT = 6.0
MAX_RADIUS = INNER_RADIUS + TOOTH_HEIGHT
THICKNESS = 10.0
TOOTH_COUNT = 24
PITCH_ANGLE = 360.0 / TOOTH_COUNT
GAP_RATIO = 0.6
GAP_ANGLE = PITCH_ANGLE * GAP_RATIO
MID_RADIUS = INNER_RADIUS + TOOTH_HEIGHT / 2.0
GAP_WIDTH = 2 * MID_RADIUS * (GAP_ANGLE * 3.14 / 360.0)
RADIAL_HEIGHT = TOOTH_HEIGHT
CHAMFER_DIST = 0.5

base = s3d.cylinder("base", 2 * OUTER_RADIUS, THICKNESS)
groove_outer_radius = OUTER_RADIUS - 1
groove_inner_radius = OUTER_RADIUS - 3
groove_depth = THICKNESS / 2
groove = s3d.tube("groove cutter", 2 * groove_outer_radius, 2 * groove_inner_radius, groove_depth)
groove = s3d.at(groove, z=THICKNESS - groove_depth)
s3d.cut(base, groove)
s3d.chamfer(base, CHAMFER_DIST, edges="top bottom")