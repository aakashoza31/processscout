import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 20.0
SHAFT_RADIUS = 8.0
HOUSING_HALF_LENGTH = 30.0
FLANGE_THICKNESS = 5.0
FLANGE_RADIUS = 55.0
CHAMFER_SIZE = 1.0
CHANNEL_WIDTH = 4.0
CHANNEL_DEPTH = 10.0
CHANNEL_COUNT = 8
INLET_RADIUS = 5.0
OUTLET_RADIUS = 5.0
INLET_ANGLE = 45.0
OUTLET_ANGLE = -45.0
INLET_OFFSET = 15.0
OUTLET_OFFSET = -15.0

housing = s3d.extrude("housing", s3d.circle(OUTER_RADIUS * 2), HOUSING_HALF_LENGTH * 2)
s3d.hole(housing, INNER_RADIUS * 2)
flange = s3d.extrude("flange", s3d.circle(FLANGE_RADIUS * 2), FLANGE_THICKNESS)
s3d.hole(flange, INNER_RADIUS * 2)
s3d.at(flange, z=HOUSING_HALF_LENGTH)
s3d.join(housing, flange)
inlet = s3d.extrude("inlet tool", s3d.circle(INLET_RADIUS * 2), HOUSING_HALF_LENGTH * 2)
s3d.at(inlet, x=INNER_RADIUS + CHANNEL_DEPTH / 2, y=INLET_OFFSET, z=HOUSING_HALF_LENGTH)
outlet = s3d.extrude("outlet tool", s3d.circle(OUTLET_RADIUS * 2), HOUSING_HALF_LENGTH * 2)
s3d.at(outlet, x=INNER_RADIUS + CHANNEL_DEPTH / 2, y=OUTLET_OFFSET, z=HOUSING_HALF_LENGTH)
s3d.cut(housing, inlet, outlet)