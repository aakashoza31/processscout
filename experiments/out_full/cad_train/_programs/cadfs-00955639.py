import sand3d as s3d

LENGTH = 150.0
WIDTH = 25.0
HEIGHT = 25.0
TROUGH_RADIUS = 10.5
END_PLATE_THICKNESS = 3.0
SMALL_HOLE_DIAMETER = 1.5
RECESS_RADIUS = 11.75
RECESS_DEPTH = 2.0

body = s3d.box("body", LENGTH, WIDTH, HEIGHT)
trough = s3d.transform(s3d.cylinder("trough_tool", 2 * TROUGH_RADIUS, LENGTH + 2 * END_PLATE_THICKNESS), x=-(LENGTH + 2 * END_PLATE_THICKNESS)/2, y=0, z=HEIGHT/2, ry=90)
s3d.cut(body, trough)
left = s3d.at(s3d.box("left_plate", END_PLATE_THICKNESS, WIDTH, HEIGHT), x=-LENGTH/2 + END_PLATE_THICKNESS/2)
right = s3d.at(s3d.box("right_plate", END_PLATE_THICKNESS, WIDTH, HEIGHT), x=LENGTH/2 - END_PLATE_THICKNESS/2)
s3d.join(body, left, right)
hole_tool = s3d.transform(s3d.cylinder("hole_tool", SMALL_HOLE_DIAMETER, LENGTH + 2 * END_PLATE_THICKNESS), x=-(LENGTH + 2 * END_PLATE_THICKNESS)/2, y=-1.75, z=HEIGHT/2, ry=90)
s3d.cut(body, hole_tool)
hole_tool2 = s3d.transform(s3d.cylinder("hole_tool_2", SMALL_HOLE_DIAMETER, LENGTH + 2 * END_PLATE_THICKNESS), x=-(LENGTH + 2 * END_PLATE_THICKNESS)/2, y=1.75, z=HEIGHT/2, ry=90)
s3d.cut(body, hole_tool2)
recess = s3d.transform(s3d.cylinder("recess_tool", 2 * RECESS_RADIUS, RECESS_DEPTH), x=LENGTH/2 - RECESS_DEPTH, y=0.1, z=12.6, ry=90)
s3d.cut(body, recess)