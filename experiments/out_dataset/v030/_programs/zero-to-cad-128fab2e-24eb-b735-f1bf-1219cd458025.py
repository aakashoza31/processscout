import sand3d as s3d

OUTER_RADIUS = 50
PLATE_THICKNESS = 5
NOTCH_WIDTH = 10
NOTCH_DEPTH = 3
HUB_RADIUS = 15
HUB_HEIGHT = 4
SLOT_WIDTH = 6
SLOT_LENGTH = 30
COUNTERBORE_DIA = 12
THROUGH_HOLE_DIA = 6
COUNTERBORE_DEPTH = 2
HOLE_RADIUS_FROM_CENTER = 30
CHAMFER_SIZE = 0.8

plate = s3d.cylinder("plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
notch = s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_THICKNESS + HUB_HEIGHT + 2)
notch = s3d.at(notch, z=-1)
s3d.cut(plate, notch)
slot = s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS + HUB_HEIGHT + 2)
slot = s3d.at(slot, x=OUTER_RADIUS - SLOT_LENGTH / 2, z=-1)
s3d.cut(plate, slot)
hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
hub = s3d.at(hub, z=PLATE_THICKNESS)
s3d.join(plate, hub)
s3d.hole(plate, THROUGH_HOLE_DIA, on=s3d.ring(4, HOLE_RADIUS_FROM_CENTER))
s3d.hole(plate, THROUGH_HOLE_DIA, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH), on=s3d.ring(4, HOLE_RADIUS_FROM_CENTER))
s3d.chamfer(plate, CHAMFER_SIZE, angle=20)
s3d.soften(plate, 0.5, angle=35)