import sand3d as s3d

SIDE_LENGTH = 150
HOLE_DIAMETER = 15
HOLE_SPACING = 25
HOLE_COUNT = 5
EDGE_CHAMFER = 5

part = s3d.box("Perforated block", SIDE_LENGTH, SIDE_LENGTH, SIDE_LENGTH)
s3d.chamfer(part, EDGE_CHAMFER)
s3d.at(part, z=SIDE_LENGTH / 2)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, HOLE_COUNT, HOLE_SPACING, HOLE_SPACING, on=s3d.Frame((0, 0, SIDE_LENGTH))))
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, HOLE_COUNT, HOLE_SPACING, HOLE_SPACING, on=s3d.Frame((0, 0, SIDE_LENGTH), normal=(1, 0, 0), up=(0, 0, 1))))
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, HOLE_COUNT, HOLE_SPACING, HOLE_SPACING, on=s3d.Frame((0, 0, SIDE_LENGTH), normal=(0, 1, 0), up=(0, 0, 1))))