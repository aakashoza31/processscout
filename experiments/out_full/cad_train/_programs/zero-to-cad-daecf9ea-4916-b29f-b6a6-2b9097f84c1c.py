import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 4.0
FILLET_RADIUS = 5.0
CHAMFER_DISTANCE = 0.5
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_SPACING = 12.0
NUM_SLOTS = 3
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 10.0
RIB_EXTRA = 2.0
RIB_WIDTH = 12.0

base = s3d.extrude("base", s3d.poly([
    (-35.0, -20.0), (39.5, -20.0), (40.0, -19.5),
    (40.0, 19.5), (39.5, 20.0), (-39.5, 20.0),
    (-40.0, 19.5), (-40.0, -15.0),
    s3d.arc(center=(-35.0, -15.0), r=FILLET_RADIUS, start=180, end=270),
]), PLATE_THICKNESS)
slots = s3d.at(s3d.extrude("slot_tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 3), on=s3d.grid(1, NUM_SLOTS, 0, SLOT_SPACING), z=-PLATE_THICKNESS)
s3d.cut(base, slots)
rib = s3d.extrude("rib", s3d.rect(PLATE_LENGTH, RIB_WIDTH), PLATE_THICKNESS + RIB_EXTRA)
s3d.join(base, rib)