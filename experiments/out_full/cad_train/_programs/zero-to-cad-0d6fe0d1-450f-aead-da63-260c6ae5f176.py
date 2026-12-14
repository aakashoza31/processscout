import sand3d as s3d

JAW_HEIGHT = 40.0
GRIP_OUTER_RADIUS = 30.0
WALL_THICKNESS = 5.0
GRIP_INNER_RADIUS = GRIP_OUTER_RADIUS - WALL_THICKNESS
FLANGE_RADIUS = 45.0
FLANGE_THICKNESS = 8.0
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 35.0
HOLE_COUNT = 6
OVERLAP = 0.5

jaw = s3d.extrude("jaw", s3d.circle(GRIP_OUTER_RADIUS * 2), JAW_HEIGHT)
s3d.hole(jaw, GRIP_INNER_RADIUS * 2)
flange = s3d.at(s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=JAW_HEIGHT - OVERLAP)
s3d.join(jaw, flange)
hole_depth = FLANGE_THICKNESS + 1
hole_center_z = JAW_HEIGHT - OVERLAP + FLANGE_THICKNESS - hole_depth / 2
holes = s3d.at(s3d.cylinder("hole cutter", HOLE_DIAMETER, hole_depth), z=hole_center_z)
s3d.cut(jaw, s3d.at(holes, on=s3d.grid(HOLE_COUNT, 1, HOLE_PATTERN_RADIUS)))