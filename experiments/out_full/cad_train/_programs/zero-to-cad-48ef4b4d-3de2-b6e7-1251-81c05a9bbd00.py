import sand3d as s3d

CASE_HEIGHT = 60.0
CASE_WIDTH = 50.0
WALL_THICKNESS = 3.0
CHAMFER_HEIGHT = 10.0
CHAMFER_DISTANCE = 2.0
FILLET_RADIUS = 1.5
RIB_WIDTH = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 15.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 20.0
HOLE_ROWS = 2

outer_radius = CASE_WIDTH / 2
inner_radius = outer_radius - WALL_THICKNESS
revolved_height = CASE_HEIGHT - CHAMFER_HEIGHT
boolean_clearance = WALL_THICKNESS
notch_depth = FILLET_RADIUS
notch_cutter_depth = notch_depth + boolean_clearance
rib_center_x = inner_radius + RIB_THICKNESS / 2
rib_center_z = 5.0

case_shell = s3d.cylinder("case", CASE_WIDTH, revolved_height)
inner_cutter = s3d.at(s3d.cylinder("inner cutter", 2 * inner_radius, revolved_height + 2 * boolean_clearance), z=-boolean_clearance)
s3d.cut(case_shell, inner_cutter)
notch = s3d.at(s3d.cylinder("rim notch", 2 * FILLET_RADIUS, notch_cutter_depth), x=inner_radius, z=revolved_height - notch_cutter_depth / 2 + boolean_clearance - notch_cutter_depth / 2)
s3d.cut(case_shell, notch)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=rib_center_x, z=rib_center_z - RIB_HEIGHT / 2)
s3d.join(case_shell, rib)