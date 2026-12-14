import sand3d as s3d

OUTER_DIAMETER = 80.0
HOUSING_LENGTH = 100.0
WALL_THICKNESS = 5.0
INLET_DIAMETER = 15.0
OUTLET_DIAMETER = 12.0
INLET_OFFSET_ALONG_Z = 30.0
OUTLET_OFFSET_ALONG_Z = -30.0
SEAM_GAP = 2.0
CHAMFER_SIZE = 0.8
TAB_WIDTH = 12.0
TAB_HEIGHT = 30.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body_x = -TAB_WIDTH / 2
tab_x = outer_radius + TAB_WIDTH / 2 - TAB_WIDTH / 2
cutter_length = 2 * OUTER_DIAMETER + WALL_THICKNESS + TAB_WIDTH
inlet_z = HOUSING_LENGTH / 2 + INLET_OFFSET_ALONG_Z
outlet_z = HOUSING_LENGTH / 2 + OUTLET_OFFSET_ALONG_Z
housing = s3d.at(s3d.extrude("housing", s3d.circle(OUTER_DIAMETER), HOUSING_LENGTH), x=body_x)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, HOUSING_LENGTH), x=tab_x)
s3d.join(housing, tab)
cavity = s3d.at(s3d.extrude("cavity", s3d.circle(inner_radius * 2), HOUSING_LENGTH), x=body_x)
s3d.cut(housing, cavity)
inlet = s3d.at(s3d.cylinder("inlet cutter", INLET_DIAMETER, cutter_length), x=body_x, z=inlet_z, ry=90)
outlet = s3d.at(s3d.cylinder("outlet cutter", OUTLET_DIAMETER, cutter_length), x=body_x, z=outlet_z, ry=90)
s3d.cut(housing, inlet, outlet)