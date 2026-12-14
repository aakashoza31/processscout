import sand3d as s3d
HOLE_RADIUS = 2.38
HOLE_SPACING = 127.0
END_RADIUS = 5.56
PLATE_THICKNESS = 3.175
PLATE_OFFSET = 25.4
SIDE_Y = 4.17
TANGENT_X = 3.675
PLATE_LENGTH = 128.9
ring = s3d.at(s3d.tube("Left ring", END_RADIUS * 2, HOLE_RADIUS * 2, PLATE_THICKNESS), x=-63.5)
strip = s3d.extrude("Tapered strip", s3d.poly([(-58, -SIDE_Y), (64.45, -SIDE_Y), (64.45, SIDE_Y), (-58, -SIDE_Y + 0.01)]), PLATE_THICKNESS)
s3d.at(strip, z=0)