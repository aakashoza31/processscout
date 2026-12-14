import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 25.0
PLATE_THICKNESS = 5.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 1.0
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 0.3
SLOT_WIDTH = 6.0
SLOT_LENGTH = 12.0
SLOT_OFFSET = 10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
RIB_LENGTH = 30.0

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.soften(plate, FILLET_RADIUS)
s3d.hole(plate, INNER_DIAMETER)
groove_outer = s3d.at(s3d.cylinder("groove outer", OUTER_DIAMETER, GROOVE_DEPTH), z=PLATE_THICKNESS - GROOVE_DEPTH)
groove_inner = s3d.at(s3d.cylinder("groove inner", OUTER_DIAMETER - 2 * GROOVE_WIDTH, GROOVE_DEPTH), z=PLATE_THICKNESS - GROOVE_DEPTH)
groove = s3d.cut(groove_outer, groove_inner)
s3d.cut(plate, groove)
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS * 2), y=OUTER_DIAMETER / 2 - SLOT_OFFSET, z=-PLATE_THICKNESS / 2)
s3d.cut(plate, slot)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), y=OUTER_DIAMETER / 2 - SLOT_OFFSET, z=PLATE_THICKNESS)
s3d.join(plate, rib)