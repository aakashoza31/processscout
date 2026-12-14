import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 5.0
PLATE_CORNER_RADIUS = 5.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 2.0
SLOT_MARGIN = 5.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 8.0
PERFORATION_DIAMETER = 2.0
HOLE_SPACING = 5.0
BLIND_HOLE_DIAMETER = 4.0
BLIND_HOLE_DEPTH = 3.0
CHAMFER_DISTANCE = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=-PLATE_WIDTH / 4, z=PLATE_THICKNESS)
s3d.join(plate, rib)
slot_center_x = -PLATE_WIDTH / 2 + SLOT_MARGIN + SLOT_LENGTH / 2
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS), x=slot_center_x, z=RIB_THICKNESS)
s3d.cut(plate, slot)
num_holes = int((SLOT_LENGTH - HOLE_SPACING) / HOLE_SPACING)
first_hole_x = slot_center_x - SLOT_LENGTH / 2 + HOLE_SPACING / 2
s3d.hole(plate, PERFORATION_DIAMETER, on=s3d.grid(num_holes, 1, HOLE_SPACING).move(x=first_hole_x))
blind_hole_x = PLATE_WIDTH / 2 - 10.0
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((blind_hole_x, 0, PLATE_THICKNESS + RIB_THICKNESS)))
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)
