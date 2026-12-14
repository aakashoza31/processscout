import sand3d as s3d

SHAFT_DIAMETER = 10.0
COLLAR_OUTER_DIAMETER = 30.0
COLLAR_WIDTH = 15.0
WALL_THICKNESS = 1.524
DRAFT_AMOUNT = 0.508
SET_SCREW_DIAMETER = 2.0
SET_SCREW_DEPTH = 5.0
CHAMFER_DISTANCE = 0.2
TAB_WIDTH = 5.0
TAB_HEIGHT = 10.0
TAB_DEPTH = 2.0

inner_radius = SHAFT_DIAMETER / 2
outer_radius = COLLAR_OUTER_DIAMETER / 2
outer_radius_top = outer_radius + DRAFT_AMOUNT
radial_hole_depth = WALL_THICKNESS + 0.2
inner_hole_radius = inner_radius - WALL_THICKNESS / 2

collar = s3d.cone("collar", COLLAR_OUTER_DIAMETER, COLLAR_WIDTH, d2=2 * outer_radius_top)
s3d.hole(collar, SHAFT_DIAMETER)
outer_tool = s3d.extrude("outer screw cut", s3d.circle(SET_SCREW_DIAMETER), radial_hole_depth, both=True, on=s3d.Frame((outer_radius_top - radial_hole_depth / 2, 0, COLLAR_WIDTH / 2), normal=(1, 0, 0)))
s3d.cut(collar, outer_tool)
inner_tool = s3d.extrude("inner screw cut", s3d.circle(SET_SCREW_DIAMETER), SET_SCREW_DEPTH, both=True, on=s3d.Frame((inner_hole_radius + SET_SCREW_DEPTH / 2, 0, COLLAR_WIDTH / 2), normal=(1, 0, 0)))
s3d.cut(collar, inner_tool)
recess = s3d.at(s3d.box("mounting tab recess", TAB_DEPTH, TAB_WIDTH, TAB_HEIGHT), x=outer_radius_top - TAB_DEPTH / 2, z=(COLLAR_WIDTH - TAB_HEIGHT) / 2)
s3d.cut(collar, recess)
s3d.chamfer(collar, CHAMFER_DISTANCE, angle=30)