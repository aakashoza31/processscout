import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 20.0
RAIL_HEIGHT = 6.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 10.0
FOOT_THICKNESS = 4.0
NOTCH_WIDTH = 4.0

inner_width = RAIL_WIDTH - 2 * WALL_THICKNESS
inner_height = RAIL_HEIGHT - 2 * WALL_THICKNESS
rail = s3d.box("rail", RAIL_LENGTH, RAIL_WIDTH, RAIL_HEIGHT)
inner = s3d.at(s3d.box("inner cutter", RAIL_LENGTH + 2 * WALL_THICKNESS, inner_width, inner_height), z=RAIL_HEIGHT / 2 + WALL_THICKNESS - inner_height / 2)
s3d.cut(rail, inner)
notch = s3d.at(s3d.box("notch cutter", RAIL_LENGTH + 2 * WALL_THICKNESS, NOTCH_WIDTH, RAIL_HEIGHT), y=RAIL_WIDTH / 2 - NOTCH_WIDTH / 2)
s3d.cut(rail, notch)
s3d.chamfer(rail, CHAMFER_SIZE, edges="all", angle=10)
foot = s3d.at(s3d.box("end foot", FOOT_THICKNESS, RAIL_WIDTH, RAIL_HEIGHT), x=-RAIL_LENGTH / 2 - FOOT_THICKNESS / 2)
s3d.join(rail, foot)
s3d.hole(rail, HOLE_DIAMETER, on=[(-40, 0), (-10, 0), (20, 0), (50, 0)])