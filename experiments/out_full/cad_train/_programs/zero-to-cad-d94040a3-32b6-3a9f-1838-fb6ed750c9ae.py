import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
WALL_THICKNESS = 2.0
HINGE_GAP = 1.5
HINGE_HEIGHT = 10.0
VENT_WIDTH = 30.0
VENT_HEIGHT = 5.0
VENT_DEPTH = 3.0
BOTTOM_FILLET_RADIUS = 3.0
EDGE_CHAMFER = 0.5
outer_radius = OUTER_WIDTH / 2
upper_radius = outer_radius - HINGE_GAP
inner_radius = outer_radius - WALL_THICKNESS
inner_upper_radius = upper_radius - WALL_THICKNESS
cavity_floor = WALL_THICKNESS
cavity_ceiling = OUTER_HEIGHT - WALL_THICKNESS
lower_cavity_height = HINGE_HEIGHT - 2 * WALL_THICKNESS
upper_cavity_height = cavity_ceiling - HINGE_HEIGHT
slot_cutter_depth = VENT_DEPTH + WALL_THICKNESS
body = s3d.cylinder("enclosure", OUTER_WIDTH, HINGE_HEIGHT)
upper = s3d.at(s3d.cylinder("upper body", 2 * upper_radius, OUTER_HEIGHT - HINGE_HEIGHT), z=HINGE_HEIGHT)
s3d.join(body, upper)
lower_cavity = s3d.at(s3d.cylinder("lower cavity", 2 * inner_radius, lower_cavity_height), z=cavity_floor)
s3d.cut(body, lower_cavity)
upper_cavity = s3d.at(s3d.cylinder("upper cavity", 2 * inner_upper_radius, upper_cavity_height), z=HINGE_HEIGHT)
s3d.cut(body, upper_cavity)
vent = s3d.at(s3d.box("vent cutter", VENT_WIDTH, VENT_HEIGHT, slot_cutter_depth), z=OUTER_HEIGHT - slot_cutter_depth)
s3d.cut(body, vent)
s3d.fillet(body, BOTTOM_FILLET_RADIUS, edges="bottom")
s3d.chamfer(body, EDGE_CHAMFER, edges="all")