import sand3d as s3d
WIDTH = 25.4
LENGTH = 25.4
THICKNESS = 12.7
HOLE_DIAMETER = 11.02
HOLE_DEPTH = 11.82
plate = s3d.box("Part", WIDTH, LENGTH, THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=plate.face("top"))
s3d.at(plate, z=25.4)