import sand3d as s3d

BODY_OUTER_DIA = 60.0
BODY_LENGTH = 80.0
WALL_THICKNESS = 4.0
INLET_DIA = 20.0
OUTLET_DIA = 15.0
COUNTERBORE_DIA = 30.0
COUNTERBORE_DEPTH = 8.0
GROOVE_CENTER_Y = 40.0
GROOVE_HEIGHT = 6.0
GROOVE_DEPTH = 2.0
FLANGE_EXTRA_RADIUS = 12.0
FLANGE_THICK = 5.0
CHAMFER = 1.0

outer_radius = BODY_OUTER_DIA / 2
flange_radius = outer_radius + FLANGE_EXTRA_RADIUS
body = s3d.revolve("parametric_body", [(0, 0), (outer_radius, 0), (outer_radius, BODY_LENGTH - FLANGE_THICK), (flange_radius, BODY_LENGTH - FLANGE_THICK), (flange_radius, BODY_LENGTH - CHAMFER), (flange_radius - CHAMFER, BODY_LENGTH), (0, BODY_LENGTH)])
inlet_tool = s3d.at(s3d.cylinder("inlet_cutter", INLET_DIA, BODY_LENGTH), rx=90)
s3d.cut(body, inlet_tool)
counterbore_tool = s3d.at(s3d.cylinder("counterbore_cutter", COUNTERBORE_DIA, COUNTERBORE_DEPTH), rx=90)
s3d.cut(body, counterbore_tool)