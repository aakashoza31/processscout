import sand3d as s3d

JAW_LENGTH = 80.0
JAW_WIDTH = 40.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 6.0
OUTER_RADIUS = JAW_WIDTH / 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
INNER_LENGTH = JAW_LENGTH - 2.0 * WALL_THICKNESS
HOLE_OFFSET = OUTER_RADIUS - WALL_THICKNESS / 2.0
HOLE_CUTTER_LENGTH = JAW_LENGTH * 2.0

jaw = s3d.cylinder("Jaw", JAW_WIDTH, JAW_LENGTH)
interior = s3d.at(s3d.cylinder("Interior", INNER_RADIUS * 2, INNER_LENGTH), z=WALL_THICKNESS)
s3d.cut(jaw, interior)
s3d.fillet(jaw, FILLET_RADIUS, edges="top bottom")
cutters = [
    s3d.at(s3d.cylinder("Radial hole cutter", HOLE_DIAMETER, HOLE_CUTTER_LENGTH), x=HOLE_OFFSET, y=0, z=JAW_LENGTH / 2, ry=90),
    s3d.at(s3d.cylinder("Radial hole cutter", HOLE_DIAMETER, HOLE_CUTTER_LENGTH), x=-HOLE_OFFSET, y=0, z=JAW_LENGTH / 2, ry=90),
]
s3d.cut(jaw, cutters)
