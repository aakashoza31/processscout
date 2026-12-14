import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
CAVITY_DEPTH = 3.0
CAVITY_MARGIN = 5.0
ALIGN_HOLE_DIA = 6.0
EDGE_CHAMFER = 1.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
rib_count = int((PLATE_WIDTH - 2 * CAVITY_MARGIN) // RIB_SPACING) + 1
cavity_width = PLATE_LENGTH - 2 * CAVITY_MARGIN
cavity_length = PLATE_WIDTH - 2 * CAVITY_MARGIN
rib_center_x = -PLATE_LENGTH / 2 + CAVITY_MARGIN + RIB_WIDTH / 2
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), x=rib_center_x, z=PLATE_THICKNESS, on=s3d.grid(1, rib_count, 0, RIB_SPACING))
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.rect(cavity_width, cavity_length), depth=CAVITY_DEPTH, on=plate.face("bottom"))
s3d.hole(plate, ALIGN_HOLE_DIA)
s3d.chamfer(plate, EDGE_CHAMFER, edges="bottom")