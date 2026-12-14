import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_HEIGHT = 20.0
PLATE_THICKNESS = 8.0
GAP = 5.0
WEB_THICKNESS = 8.0
EYE_DIAMETER = 10.0
EYE_DEPTH = 8.0
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_CBORE_DIAMETER = 7.0
MOUNTING_HOLE_CBORE_DEPTH = 3.0
MOUNTING_HOLE_OFFSET_FROM_EDGE = 6.0
MOUNTING_HOLE_PATTERN_SPACING = 30.0
CHAMFER = 1.0

plate_center_offset = GAP / 2 + PLATE_THICKNESS / 2
left = s3d.at(s3d.box("LeftPlate", PLATE_THICKNESS, PLATE_HEIGHT, PLATE_THICKNESS), x=-plate_center_offset)
right = s3d.at(s3d.box("RightPlate", PLATE_THICKNESS, PLATE_HEIGHT, PLATE_THICKNESS), x=plate_center_offset)
web = s3d.box("Web", WEB_THICKNESS, PLATE_HEIGHT + GAP, PLATE_THICKNESS)
body = s3d.join(left, right, web)
s3d.chamfer(body, CHAMFER)
s3d.hole(body, EYE_DIAMETER, depth=PLATE_THICKNESS, on=(0, 0))
left_hole_x = -plate_center_offset - PLATE_THICKNESS / 2 + MOUNTING_HOLE_OFFSET_FROM_EDGE
hole_y_top = PLATE_HEIGHT / 2 - MOUNTING_HOLE_OFFSET_FROM_EDGE
hole_y_bottom = -PLATE_HEIGHT / 2 + MOUNTING_HOLE_OFFSET_FROM_EDGE
mounts = s3d.grid(2, 2, 0, hole_y_top - hole_y_bottom)
left_frames = [frame.move(x=left_hole_x) for frame in mounts]
right_frames = [frame.move(x=-left_hole_x) for frame in mounts]
s3d.hole(body, MOUNTING_HOLE_DIAMETER, on=left_frames + right_frames, cbore=(MOUNTING_HOLE_CBORE_DIAMETER, MOUNTING_HOLE_CBORE_DEPTH))