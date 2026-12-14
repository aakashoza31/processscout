import sand3d as s3d

ROD_RADIUS = 6.0
ROD_LENGTH = 106.0
END_CHAMFER = 0.5
SLOT_HALF_WIDTH = 10.0
SLOT_FRONT_Y = 9.5
SLOT_BACK_Y = 4.5
SLOT_DEPTH = 10.0
CROSS_HOLE_RADIUS = 1.5
CROSS_HOLE_POSITION = 5.0
CROSS_HOLE_DEPTH = 25.0

rod = s3d.cylinder("Rod", 2 * ROD_RADIUS, ROD_LENGTH)
s3d.chamfer(rod, END_CHAMFER, angle=30)
slot = s3d.at(s3d.box("Top recess", 2 * SLOT_HALF_WIDTH, SLOT_FRONT_Y - SLOT_BACK_Y, SLOT_DEPTH), y=(SLOT_FRONT_Y + SLOT_BACK_Y) / 2, z=ROD_LENGTH - SLOT_DEPTH)
s3d.cut(rod, slot)
cross_frame = s3d.Frame((0, 0, CROSS_HOLE_POSITION), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(rod, 2 * CROSS_HOLE_RADIUS, on=cross_frame, depth=CROSS_HOLE_DEPTH)