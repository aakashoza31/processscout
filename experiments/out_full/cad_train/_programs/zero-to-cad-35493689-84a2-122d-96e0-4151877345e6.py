import sand3d as s3d

OUTER_DIAMETER = 80
INNER_DIAMETER = 30
WIDTH = 20
GROOVE_WIDTH = 6
GROOVE_DEPTH = 4
OIL_GROOVE_WIDTH = 8
OIL_GROOVE_DEPTH = 2
SET_SCREW_DIAMETER = 4
SET_SCREW_OFFSET = 12
KEY_WIDTH = 5
KEY_DEPTH = 2
CHAMFER_DISTANCE = 1

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
oil_groove_inner_radius = outer_radius - OIL_GROOVE_DEPTH
part = s3d.revolve("Part", [
    (outer_radius - CHAMFER_DISTANCE, WIDTH / 2),
    (outer_radius, WIDTH / 2 - CHAMFER_DISTANCE),
    (outer_radius, WIDTH / 2 - GROOVE_WIDTH),
    (oil_groove_inner_radius, WIDTH / 2 - GROOVE_WIDTH),
    (oil_groove_inner_radius, OIL_GROOVE_WIDTH),
    (outer_radius - GROOVE_DEPTH, OIL_GROOVE_WIDTH),
    (outer_radius - GROOVE_DEPTH, -WIDTH / 2 + GROOVE_WIDTH),
    (outer_radius, -WIDTH / 2 + GROOVE_WIDTH),
    (outer_radius, -WIDTH / 2),
    (inner_radius, -WIDTH / 2),
    (inner_radius, WIDTH / 2 - CHAMFER_DISTANCE),
    (inner_radius + CHAMFER_DISTANCE, WIDTH / 2),
])
s3d.at(part, z=WIDTH / 2)