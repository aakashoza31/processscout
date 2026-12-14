import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 15.0
RIB_OUTER_RADIUS = 20.0
RIB_INNER_RADIUS = 11.5
RIB_HEIGHT = 3.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 18.0
CORNER_HOLE_DIAMETER = 5.0
CORNER_HOLE_OFFSET = 10.0
CHAMFER_DISTANCE = 1.0
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
rib = s3d.tube("raised rib", RIB_OUTER_RADIUS * 2, RIB_INNER_RADIUS * 2, RIB_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER)
s3d.hole(plate, CORNER_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * CORNER_HOLE_OFFSET, PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET))
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_HEIGHT)
slot = s3d.at(slot, x=0, y=SLOT_OFFSET, z=0)
s3d.cut(plate, slot)
slot2 = s3d.at(s3d.extrude("slot cutter 2", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_HEIGHT), x=0, y=-SLOT_OFFSET, z=0)
s3d.cut(plate, slot2)