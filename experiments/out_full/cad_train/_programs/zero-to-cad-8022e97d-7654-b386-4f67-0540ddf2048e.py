import sand3d as s3d

WIDTH = 70.0
DEPTH = 20.0
THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 6.0
SLOT_OFFSET = 5.0
CATCH_RADIUS = 5.0
CATCH_OFFSET = 30.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 40.0
CHAMFER = 2.0

base = s3d.box("Base", WIDTH, DEPTH, THICKNESS)
slot_center_x = -WIDTH / 2 + SLOT_OFFSET + SLOT_WIDTH / 2
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, THICKNESS / 2, SLOT_HEIGHT), x=slot_center_x, y=DEPTH / 2 - THICKNESS / 4, z=THICKNESS / 2 - SLOT_HEIGHT / 2)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER, edges="top")
catch_center_x = -WIDTH / 2 + CATCH_OFFSET
s3d.pocket(base, s3d.circle(CATCH_RADIUS * 2), depth=THICKNESS / 2, on=s3d.Frame((catch_center_x, 0, THICKNESS)))
hole_frame = s3d.Frame((0, DEPTH / 2, THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, WIDTH - HOLE_SPACING, on=hole_frame))