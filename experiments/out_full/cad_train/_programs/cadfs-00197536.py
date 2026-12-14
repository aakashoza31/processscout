import sand3d as s3d

SIDE = 20.0
LENGTH = 500.0
BORE_DIAMETER = 5.0
SIDE_HOLE_DIAMETER = 5.0
LARGE_HOLE_DIAMETER = 5.41
CUTTER_DEPTH = SIDE + 4.0

part = s3d.box("Part", SIDE, SIDE, LENGTH)
s3d.hole(part, BORE_DIAMETER, on=s3d.Frame((0, 0, 0)))
# Transverse holes from the x-facing sides, centred at four heights.
x_holes = s3d.cylinder("x hole tool", SIDE_HOLE_DIAMETER, CUTTER_DEPTH)
x_holes = s3d.at(x_holes, rx=90, z=10)
s3d.cut(part, x_holes)
x_holes = s3d.cylinder("x hole tool", SIDE_HOLE_DIAMETER, CUTTER_DEPTH)
x_holes = s3d.at(x_holes, rx=90, z=490)
s3d.cut(part, x_holes)
x_holes = s3d.cylinder("x hole tool", SIDE_HOLE_DIAMETER, CUTTER_DEPTH)
x_holes = s3d.at(x_holes, rx=90, z=30)
s3d.cut(part, x_holes)
x_holes = s3d.cylinder("x hole tool", SIDE_HOLE_DIAMETER, CUTTER_DEPTH)
x_holes = s3d.at(x_holes, rx=90, z=457)
s3d.cut(part, x_holes)
# Transverse holes along y at the same heights, with larger openings at two positions.
y_holes = s3d.cylinder("y hole tool", LARGE_HOLE_DIAMETER, CUTTER_DEPTH)
y_holes = s3d.at(y_holes, ry=90, z=490)
s3d.cut(part, y_holes)
y_holes = s3d.cylinder("y hole tool", SIDE_HOLE_DIAMETER, CUTTER_DEPTH)
y_holes = s3d.at(y_holes, ry=90, z=10)
s3d.cut(part, y_holes)
y_holes = s3d.cylinder("y hole tool", LARGE_HOLE_DIAMETER, CUTTER_DEPTH)
y_holes = s3d.at(y_holes, ry=90, z=457)
s3d.cut(part, y_holes)
y_holes = s3d.cylinder("y hole tool", SIDE_HOLE_DIAMETER, CUTTER_DEPTH)
y_holes = s3d.at(y_holes, ry=90, z=30)
s3d.cut(part, y_holes)