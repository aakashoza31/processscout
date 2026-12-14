import sand3d as s3d

PLATE_OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 20.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_CORNER_RADIUS = 2.0
EDGE_FILLET_RADIUS = 0.5
RIB_HEIGHT = 2.0
RIB_WIDTH = 10.0
RIB_SPACING = 15.0
SLOT_OFFSET_FROM_CENTER = PLATE_OUTER_DIAMETER / 2 - SLOT_LENGTH / 2 - 5.0

plate = s3d.at(s3d.extrude("Plate", s3d.circle(PLATE_OUTER_DIAMETER), PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
slot_tool = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=SLOT_CORNER_RADIUS), PLATE_THICKNESS + 2), z=RIB_HEIGHT - 1)
slot_frames = [s3d.Frame((SLOT_OFFSET_FROM_CENTER, 0, 0)), s3d.Frame((-SLOT_OFFSET_FROM_CENTER, 0, 0)), s3d.Frame((0, SLOT_OFFSET_FROM_CENTER, 0)), s3d.Frame((0, -SLOT_OFFSET_FROM_CENTER, 0))]
s3d.cut(plate, s3d.at(slot_tool, on=slot_frames))
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="top bottom")
rib = s3d.extrude("Underside rib", s3d.rect(RIB_WIDTH, RIB_SPACING), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 2, 40, 40), z=0)
s3d.join(plate, ribs)