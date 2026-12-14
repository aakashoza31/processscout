import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
SLEEVE_LENGTH = 30.0
HOLE_PITCH_RADIUS = (OUTER_DIAMETER / 2 + INNER_DIAMETER / 2) / 2
HOLE_SIDE = 6.0
CHAMFER_DISTANCE = 1.0
NUM_HOLES = 10

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
cutter_depth = SLEEVE_LENGTH + 2 * CHAMFER_DISTANCE

sleeve = s3d.revolve("Sleeve", [
    (outer_radius - CHAMFER_DISTANCE, 0),
    (outer_radius, CHAMFER_DISTANCE),
    (outer_radius, SLEEVE_LENGTH - CHAMFER_DISTANCE),
    (outer_radius - CHAMFER_DISTANCE, SLEEVE_LENGTH),
    (inner_radius + CHAMFER_DISTANCE, SLEEVE_LENGTH),
    (inner_radius, SLEEVE_LENGTH - CHAMFER_DISTANCE),
    (inner_radius, CHAMFER_DISTANCE),
    (inner_radius + CHAMFER_DISTANCE, 0),
])
cutter = s3d.extrude("Pentagonal hole cutter", s3d.polygon(5, HOLE_SIDE), cutter_depth, both=True)
s3d.cut(sleeve, s3d.at(cutter, on=s3d.ring(NUM_HOLES, HOLE_PITCH_RADIUS)))