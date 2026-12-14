import sand3d as s3d

HALF_LENGTH = 47.498
HALF_WIDTH = 18.0467
END_RADIUS = 15.5
END_CENTER_Y = 2.55
THICKNESS = 3.048
PLATE_OFFSET = 25.4
EDGE_RADIUS = 2.54
HOLE_RADIUS = 5.5
HOLE_CENTER_Y = 2.4892
HOLE_SPACING = HALF_LENGTH

plate = s3d.box("Plate", 2 * HALF_LENGTH, 2 * HALF_WIDTH, THICKNESS)
end = s3d.at(s3d.cylinder("End", 2 * END_RADIUS, THICKNESS), x=HOLE_SPACING, y=END_CENTER_Y)
other_end = s3d.at(s3d.copy(end), x=-HOLE_SPACING)
s3d.join(plate, end, other_end)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, HOLE_SPACING * 2).move(y=HOLE_CENTER_Y))
s3d.fillet(plate, EDGE_RADIUS, edges="top bottom")