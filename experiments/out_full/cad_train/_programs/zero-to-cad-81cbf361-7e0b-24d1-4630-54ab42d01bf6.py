import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
HOUSING_LENGTH = 70.0
SHOULDER_HEIGHT = 15.0
SHOULDER_RADIUS = 5.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 6.0
GROOVE_POSITION = 30.0
WIRE_HOLE_DIAMETER = 8.0
CHAMFER_DISTANCE = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
groove_bottom = GROOVE_POSITION - GROOVE_WIDTH / 2
groove_radius = outer_radius - GROOVE_DEPTH
wire_hole_offset = (outer_radius - inner_radius) / 2 + 2
wire_hole_length = outer_radius - inner_radius + 2
wire_hole_start = inner_radius + wire_hole_offset

profile = s3d.poly([
    (inner_radius, 0),
    (outer_radius - CHAMFER_DISTANCE, 0),
    (outer_radius, CHAMFER_DISTANCE),
    (outer_radius, HOUSING_LENGTH - SHOULDER_HEIGHT),
    s3d.arc(center=(36.875, 62.5), r=8.125, start=-67.38, end=67.38),
    (outer_radius, HOUSING_LENGTH),
    s3d.arc(center=(inner_radius + SHOULDER_RADIUS, HOUSING_LENGTH - SHOULDER_RADIUS), r=SHOULDER_RADIUS, start=90, end=0),
    (inner_radius, 0),
])
housing = s3d.revolve("housing", profile)
groove_tool = s3d.at(s3d.cylinder("groove_tool", groove_radius * 2, GROOVE_WIDTH), z=groove_bottom)
s3d.cut(housing, groove_tool)
wire_tool = s3d.at(s3d.cylinder("wire_tool", WIRE_HOLE_DIAMETER, wire_hole_length), x=wire_hole_start, z=HOUSING_LENGTH / 2, ry=90)
s3d.cut(housing, wire_tool)