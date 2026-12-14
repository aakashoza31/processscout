import sand3d as s3d

WIDTH = 70.0
DEPTH = 50.0
THICKNESS = 4.0
CORNER_RADIUS = 2.5
CHAMFER = 0.4
SNAP_WIDTH = 10.0
SNAP_HEIGHT = 2.0
SNAP_THICKNESS = 1.0
SNAP_OFFSET_FROM_EDGE = 6.0
SIDE_SLOT_WIDTH = 5.0
SIDE_SLOT_HEIGHT = 12.0
SIDE_SLOT_DEPTH = 3.0
SIDE_SLOT_OFFSET_FROM_FRONT = 8.0

plate = s3d.extrude("Cover", s3d.rect(WIDTH, DEPTH, r=CORNER_RADIUS), THICKNESS)
s3d.chamfer(plate, CHAMFER, angle=45)
ridge_center_x = -WIDTH / 2 + SNAP_OFFSET_FROM_EDGE + SNAP_WIDTH / 2
ridge = s3d.box("snap ridge", SNAP_WIDTH, SNAP_HEIGHT, SNAP_THICKNESS)
ridge = s3d.at(ridge, x=ridge_center_x, z=-SNAP_THICKNESS)
s3d.join(plate, ridge)
slot_center_y = -DEPTH / 2 + SIDE_SLOT_OFFSET_FROM_FRONT + SIDE_SLOT_HEIGHT / 2
cutter_extra = CHAMFER + 1.0
cutter = s3d.box("side slot tool", SIDE_SLOT_DEPTH + cutter_extra, SIDE_SLOT_WIDTH, SIDE_SLOT_HEIGHT)
cutter = s3d.at(cutter, x=WIDTH / 2 - SIDE_SLOT_DEPTH / 2, y=slot_center_y, z=THICKNESS / 2 - SIDE_SLOT_HEIGHT / 2)
s3d.cut(plate, cutter)
