import sand3d as s3d

OVERALL_DIAMETER = 80.0
WALL_THICKNESS = 4.0
HEIGHT = 30.0
CHAMFER_DISTANCE = 0.5
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = WALL_THICKNESS
GROOVE_COUNT = 4

cavity_radius = OVERALL_DIAMETER / 2 - WALL_THICKNESS
outer_radius = OVERALL_DIAMETER / 2
ring = s3d.revolve("Ring", [
    (cavity_radius + CHAMFER_DISTANCE, 0),
    (outer_radius - CHAMFER_DISTANCE, 0),
    (outer_radius, CHAMFER_DISTANCE),
    (outer_radius, HEIGHT - CHAMFER_DISTANCE),
    (outer_radius - CHAMFER_DISTANCE, HEIGHT),
    (cavity_radius + CHAMFER_DISTANCE, HEIGHT),
    (cavity_radius, HEIGHT - CHAMFER_DISTANCE),
    (cavity_radius, CHAMFER_DISTANCE),
])
slot_height = HEIGHT * 0.6
cutter_extra_depth = GROOVE_DEPTH + 2.0
cutter = s3d.at(s3d.box("SlotCutter", cutter_extra_depth, GROOVE_WIDTH, slot_height), x=outer_radius + GROOVE_DEPTH / 2, z=0)
s3d.cut(ring, s3d.at(cutter, on=s3d.ring(GROOVE_COUNT, 0)))