import sand3d as s3d
OUTER_DIAMETER = 60
THICKNESS = 10
THROUGH_HOLE_DIAMETER = 10
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_OFFSET = 20
SLOT_LENGTH = 30
SLOT_WIDTH = 6
RECESS_DIAMETER = 20
RECESS_DEPTH = 2
RIB_WIDTH = 10
RIB_THICKNESS = 2
RIB_HEIGHT = 5

plate = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom")
s3d.fillet(plate, FILLET_RADIUS, edges="bottom")
s3d.hole(plate, THROUGH_HOLE_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, THICKNESS), z=0)
s3d.cut(plate, slot)
s3d.pocket(plate, s3d.circle(RECESS_DIAMETER), depth=RECESS_DEPTH, on=plate.face("top"))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(4, OUTER_DIAMETER / 2 - RIB_THICKNESS), z=THICKNESS)
s3d.join(plate, ribs)