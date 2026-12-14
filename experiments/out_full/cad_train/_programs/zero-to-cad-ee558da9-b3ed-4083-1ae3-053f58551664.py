import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
PLATE_THICKNESS = 10.0
CENTER_HOLE_DIAMETER = 10.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 30.0
RECESSED_FILLET_RADIUS = 4.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_LENGTH = 12.0
RIB_COUNT = 6

plate = s3d.cylinder("BasePlate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, CENTER_HOLE_DIAMETER)
mount_frames = s3d.ring(4, MOUNT_HOLE_OFFSET, start=0, angle=360)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mount_frames)
slot_start = INNER_DIAMETER / 2 + CENTER_HOLE_DIAMETER / 2
slot_end = OUTER_DIAMETER / 2 - SLOT_WIDTH / 2
slot = s3d.extrude("BridgingSlot", s3d.rect(SLOT_WIDTH, slot_end - slot_start), PLATE_THICKNESS + PLATE_THICKNESS)
slot = s3d.at(slot, x=SLOT_WIDTH / 2, y=0, z=-PLATE_THICKNESS / 2, anchor="center")
s3d.cut(plate, slot)
pocket = s3d.cylinder("RecessedPocket", OUTER_DIAMETER - 2 * RECESSED_FILLET_RADIUS, RECESSED_FILLET_RADIUS + PLATE_THICKNESS)
pocket = s3d.at(pocket, z=PLATE_THICKNESS - RECESSED_FILLET_RADIUS)
s3d.cut(plate, pocket)

def rib():
    return s3d.box("UndersideRib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT)
ribs = s3d.at(rib(), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - RIB_WIDTH / 2), z=-RIB_HEIGHT)
s3d.join(plate, ribs)