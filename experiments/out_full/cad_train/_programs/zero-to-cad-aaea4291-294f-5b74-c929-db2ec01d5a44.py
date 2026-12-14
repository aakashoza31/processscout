import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
VENT_HOLE_DIA = 3.0
VENT_ROWS = 3
VENT_COLS = 4
VENT_SPACING = 10.0

outer_radius = CAP_DIAMETER / 2.0
inner_radius = outer_radius - WALL_THICKNESS
cutter_clearance = WALL_THICKNESS / 10.0
cavity_height = CAP_HEIGHT - WALL_THICKNESS + cutter_clearance
body = s3d.cylinder("Cap", CAP_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", inner_radius * 2, cavity_height), z=-cutter_clearance)
s3d.cut(body, cavity)
groove_radius = outer_radius - GROOVE_DEPTH / 2.0
groove_bottom = CAP_HEIGHT / 2.0 - GROOVE_WIDTH / 2.0
groove_tool = s3d.at(s3d.cylinder("Groove", groove_radius * 2, GROOVE_WIDTH), z=groove_bottom)
s3d.cut(body, groove_tool)
rib = s3d.at(s3d.box("Internal rib", RIB_THICKNESS, RIB_HEIGHT, WALL_THICKNESS), x=inner_radius, z=CAP_HEIGHT / 2.0)
s3d.join(body, rib)
s3d.hole(body, VENT_HOLE_DIA, depth=WALL_THICKNESS + 2.0 * cutter_clearance, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING).move(z=CAP_HEIGHT))
s3d.fillet(body, FILLET_RADIUS, edges="all")