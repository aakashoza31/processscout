import sand3d as s3d

OUTER_DIAMETER = 90.0
SHELL_HEIGHT = 40.0
SHELL_THICKNESS = 4.0
CHAMFER_DISTANCE = 0.5
OPENING_WIDTH = 20.0
OPENING_HEIGHT = 6.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 2.0
RIB_COUNT = 6
RIB_BASE_OFFSET = 10.0
POCKET_WIDTH_FACTOR = 0.6
POCKET_HEIGHT_FACTOR = 0.3

outer_radius = OUTER_DIAMETER / 2
pocket_width = outer_radius * POCKET_WIDTH_FACTOR
pocket_height = SHELL_HEIGHT * POCKET_HEIGHT_FACTOR
pocket_depth = SHELL_THICKNESS * 1.5
opening_depth = SHELL_THICKNESS * 2
inner_radius = outer_radius - SHELL_THICKNESS
cavity_height = SHELL_HEIGHT - 2 * SHELL_THICKNESS

body = s3d.at(s3d.cylinder("Housing", OUTER_DIAMETER, SHELL_HEIGHT), z=RIB_WIDTH/2)
s3d.cut(body, s3d.at(s3d.box("Top opening", OPENING_WIDTH, OPENING_HEIGHT, opening_depth), z=SHELL_HEIGHT-opening_depth+RIB_WIDTH/2))
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * SHELL_THICKNESS, cavity_height), z=SHELL_THICKNESS+RIB_WIDTH/2)
s3d.cut(body, cavity)
s3d.cut(body, s3d.at(s3d.box("Bottom pocket", pocket_width, pocket_height, pocket_depth), z=RIB_WIDTH/2))
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_WIDTH), x=inner_radius+RIB_THICKNESS/2, y=RIB_BASE_OFFSET+RIB_HEIGHT/2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0), z=0)
s3d.join(body, ribs)
