import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 30.0
PLATE_THICKNESS = 8.0
CHAMFER_DISTANCE = 2.0
FILLET_RADIUS = 1.5
CLEARANCE_HOLE_DIAMETER = 4.0
CLEARANCE_HOLE_POSITION = 35.0
SPRING_TAB_TOTAL_WIDTH = 20.0
SPRING_TAB_HEIGHT = 6.0
SPRING_TAB_GAP = 2.0
SPRING_TAB_OFFSET = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0

plate = s3d.extrude("result", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER)
slot_width = (SPRING_TAB_TOTAL_WIDTH - SPRING_TAB_GAP) / 2
left_center = SPRING_TAB_OFFSET - (SPRING_TAB_GAP / 2 + slot_width / 2)
right_center = SPRING_TAB_OFFSET + (SPRING_TAB_GAP / 2 + slot_width / 2)
left_slot = s3d.at(s3d.box("spring tab slot", slot_width, PLATE_THICKNESS, SPRING_TAB_HEIGHT), x=left_center, y=PLATE_DEPTH / 2 - PLATE_THICKNESS / 2, z=(PLATE_THICKNESS - SPRING_TAB_HEIGHT) / 2)
right_slot = s3d.at(s3d.box("spring tab slot", slot_width, PLATE_THICKNESS, SPRING_TAB_HEIGHT), x=right_center, y=PLATE_DEPTH / 2 - PLATE_THICKNESS / 2, z=(PLATE_THICKNESS - SPRING_TAB_HEIGHT) / 2)
s3d.cut(plate, left_slot, right_slot)
s3d.soften(plate, FILLET_RADIUS, angle=35)