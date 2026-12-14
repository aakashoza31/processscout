import sand3d as s3d

PLATE_RADIUS = 63.5
PLATE_THICKNESS = 1.3
RIM_INNER_RADIUS = 62.2
RIM_HEIGHT = 9.525
MOUNTING_HOLE_RADIUS = 2.5
MOUNTING_HOLE_SPACING = 34.925
CENTER_HOLE_RADIUS = 17.0
SIDE_HOLE_RADIUS = 1.75
SIDE_HOLE_HEIGHT = 7.825
SIDE_HOLE_CIRCLE_RADIUS = 63.9
SIDE_HOLE_COUNT = 3
CUT_DEPTH = 25.0

plate = s3d.cylinder("plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
rim = s3d.tube("rim", 2 * PLATE_RADIUS, 2 * RIM_INNER_RADIUS, RIM_HEIGHT)
rim = s3d.at(rim, z=PLATE_THICKNESS)
s3d.join(plate, rim)
s3d.hole(plate, 2 * MOUNTING_HOLE_RADIUS, on=s3d.grid(2, 1, 2 * MOUNTING_HOLE_SPACING))
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)
side_tool = s3d.cylinder("radial hole tool", 2 * SIDE_HOLE_RADIUS, CUT_DEPTH)
side_tool = s3d.at(side_tool, z=SIDE_HOLE_HEIGHT, ry=-90)
s3d.cut(plate, s3d.at(side_tool, on=s3d.ring(SIDE_HOLE_COUNT, SIDE_HOLE_CIRCLE_RADIUS)))