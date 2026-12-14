import sand3d as s3d

THICKNESS = 6.35
HALF_SLOT = 3.175
SLOT_BOTTOM = 6.35
BOTTOM_HALF = 38.1
SIDE_X = 47.625
TOP_INNER_X = 25.4
TOP_Y = 101.6
SIDE_TOP_Y = 79.375
SIDE_BOTTOM_Y = -92.075
BOTTOM_Y = -101.6
TOP_RADIUS = 22.225
BOTTOM_RADIUS = 9.525
HOLE_X = 25.4
HOLE_Y = -82.55
HOLE_DIAMETER = 8.128

plate = s3d.extrude("plate", s3d.poly([
    (-BOTTOM_HALF, BOTTOM_Y), (BOTTOM_HALF, BOTTOM_Y),
    s3d.tangent_arc((SIDE_X, SIDE_BOTTOM_Y)), (SIDE_X, SIDE_TOP_Y),
    s3d.tangent_arc((TOP_INNER_X, TOP_Y)), (HALF_SLOT, TOP_Y),
    (HALF_SLOT, SLOT_BOTTOM), (-HALF_SLOT, SLOT_BOTTOM),
    (-HALF_SLOT, TOP_Y), (-TOP_INNER_X, TOP_Y),
    s3d.tangent_arc((-SIDE_X, SIDE_TOP_Y)), (-SIDE_X, SIDE_BOTTOM_Y),
    s3d.tangent_arc((-BOTTOM_HALF, BOTTOM_Y)),
]), THICKNESS, both=True)
plate = s3d.at(plate, rx=90, z=101.6)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_X * 2, on=s3d.Frame((0, 0, HOLE_Y + 101.6), normal=(0, 1, 0), up=(0, 0, 1))))