import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
FILLET_RADIUS = 2.0
VENT_HOLE_DIAMETER = 4.0
VENT_MARGIN = 8.0
VENT_COL_SPACING = 12.0
VENT_ROW_SPACING = 12.0

plate = s3d.extrude("VentilatedPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
rib = s3d.extrude("PeripheralRib", s3d.rect(PLATE_LENGTH + 2 * RIB_WIDTH, PLATE_WIDTH + 2 * RIB_WIDTH), RIB_HEIGHT)
opening = s3d.extrude("OpeningTool", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), RIB_HEIGHT + 0.01)
s3d.cut(rib, opening)
s3d.join(plate, rib)
cols = int((PLATE_LENGTH - 2 * VENT_MARGIN) // VENT_COL_SPACING) + 1
rows = int((PLATE_WIDTH - 2 * VENT_MARGIN) // VENT_ROW_SPACING) + 1
s3d.hole(plate, VENT_HOLE_DIAMETER, on=s3d.grid(cols, rows, VENT_COL_SPACING, VENT_ROW_SPACING))