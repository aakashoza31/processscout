import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
REDUCED_WALL_THICKNESS = 1.0
BODY_LENGTH = 60.0
REDUCED_SECTION_LENGTH = 20.0
SENSOR_POCKET_WIDTH = 30.0
SENSOR_POCKET_HEIGHT = 20.0
SENSOR_POCKET_DEPTH = 5.0
CHAMFER_DISTANCE = 1.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
TAB_THICKNESS = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
inner_length = BODY_LENGTH - 2 * WALL_THICKNESS
body = s3d.at(s3d.cylinder("Body", OUTER_DIAMETER, BODY_LENGTH), z=5)
cavity = s3d.at(s3d.cylinder("Internal cavity", inner_radius * 2, inner_length), z=7)
s3d.cut(body, cavity)
pocket = s3d.at(s3d.box("Sensor pocket", SENSOR_POCKET_DEPTH, SENSOR_POCKET_WIDTH, SENSOR_POCKET_HEIGHT), x=-outer_radius + WALL_THICKNESS / 2 - SENSOR_POCKET_DEPTH / 2, z=-5)
s3d.cut(body, pocket)
tab = s3d.at(s3d.box("Mounting tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=-outer_radius, z=0)
s3d.chamfer(tab, CHAMFER_DISTANCE, edges="all")
s3d.join(body, tab)