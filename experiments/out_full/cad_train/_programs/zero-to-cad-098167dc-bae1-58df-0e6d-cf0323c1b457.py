import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 8.0
WALL_THICKNESS = 3.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 1.0
POCKET_DIAMETER = 20.0
POCKET_DEPTH = 2.0
CHAMFER_SIZE = 0.5
TAB_WIDTH = 10.0
TAB_HEIGHT = 4.0
TAB_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_LENGTH = 20.0
RIB_THICKNESS = 2.0
RIB_SPACING = 30.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
cavity_radius = outer_radius - WALL_THICKNESS
groove_inner_radius = outer_radius - GROOVE_WIDTH
cavity_height = PLATE_THICKNESS - 2 * WALL_THICKNESS
plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
cavity = s3d.at(s3d.cylinder("cavity", 2 * cavity_radius, cavity_height), z=WALL_THICKNESS)
s3d.cut(plate, cavity)
s3d.hole(plate, INNER_DIAMETER)
groove = s3d.at(s3d.tube("groove cutter", OUTER_DIAMETER, 2 * groove_inner_radius, GROOVE_DEPTH), z=PLATE_THICKNESS - GROOVE_DEPTH)
s3d.cut(plate, groove)
ribs = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(2, 2, RIB_SPACING, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), on=s3d.ring(4, outer_radius - TAB_WIDTH / 2), z=PLATE_THICKNESS)
s3d.join(plate, tabs)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top bottom")