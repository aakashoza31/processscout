import sand3d as s3d

FLANGE_WIDTH = 80
FLANGE_HEIGHT = 80
THICKNESS = 5
CENTRAL_BORE_DIAMETER = 20
HOLE_DIAMETER = 8
HOLE_SPACING = 60
FILLET_RADIUS = 0.3
SLOT_LENGTH = 20
SLOT_WIDTH = 5
SLOT_MARGIN = 2
RIB_WIDTH = 10
RIB_LENGTH = 60

plate = s3d.extrude("Plate", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT, r=FILLET_RADIUS), THICKNESS)
s3d.hole(plate, CENTRAL_BORE_DIAMETER)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
plate = s3d.cut(plate,
    s3d.at(s3d.extrude("Top slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS), y=FLANGE_HEIGHT / 2 - SLOT_WIDTH / 2 - SLOT_MARGIN),
    s3d.at(s3d.extrude("Bottom slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS), y=-FLANGE_HEIGHT / 2 + SLOT_WIDTH / 2 + SLOT_MARGIN),
    s3d.at(s3d.extrude("Left slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS), x=-FLANGE_WIDTH / 2 + SLOT_WIDTH / 2 + SLOT_MARGIN),
    s3d.at(s3d.extrude("Right slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS), x=FLANGE_WIDTH / 2 - SLOT_WIDTH / 2 - SLOT_MARGIN))
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, THICKNESS / 2), z=THICKNESS / 2)
s3d.join(plate, rib)