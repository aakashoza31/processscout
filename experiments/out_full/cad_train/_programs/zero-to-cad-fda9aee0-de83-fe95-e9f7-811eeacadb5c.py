import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_SPACING = 12.0
NUM_SLOTS = 3
PILLAR_DIAMETER = 20.0
PILLAR_HEIGHT = 15.0
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0

plate = s3d.at(s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=RIB_HEIGHT)
center_opening = s3d.at(s3d.extrude("center opening", s3d.rect(PLATE_LENGTH * 0.4, PLATE_WIDTH * 0.2), PLATE_THICKNESS + 2 * CHAMFER_DISTANCE), z=RIB_HEIGHT - CHAMFER_DISTANCE)
slots = s3d.at(s3d.extrude("slots", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_DISTANCE), on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING).move(z=RIB_HEIGHT - CHAMFER_DISTANCE))
s3d.cut(plate, center_opening, slots)
pillar = s3d.at(s3d.cylinder("pillar", PILLAR_DIAMETER, PILLAR_HEIGHT), z=RIB_HEIGHT + PLATE_THICKNESS)
s3d.join(plate, pillar)
rib_width = PLATE_LENGTH - 10.0
rib_count = int((PLATE_WIDTH - 20.0) / RIB_SPACING) + 1
ribs = s3d.at(s3d.box("ribs", rib_width, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=0)
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom")