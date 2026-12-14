import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 150.0
PLATE_THICKNESS = 9.0
OUTER_CORNER_RADIUS = 10.0
NOTCH_WIDTH = 25.0
NOTCH_HEIGHT = 50.0
SMALL_HOLE_RADIUS = 2.0
LEFT_MOUNT_RADIUS = 2.5
RIGHT_MOUNT_RADIUS = 3.5
SLOT_RADIUS = 3.0
SLOT_STRAIGHT = 19.0
SLOT_CENTERS = [(-30.0, -52.5), (30.0, -52.5), (-30.0, -17.5), (30.0, -17.5), (-30.0, 17.5), (30.0, 17.5)]
HOLE_POSITIONS = [(-10.0, 45.0), (10.0, 45.0), (0.0, 70.0), (-19.0, 70.0), (19.0, 70.0), (0.0, -20.0), (-19.0, -20.0), (19.0, -20.0)]
MOUNT_HOLES = [(-40.0, 62.5), (-40.0, -15.0), (40.0, 62.5), (40.0, -15.0)]

plate = s3d.extrude(
    "plate",
    s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=OUTER_CORNER_RADIUS),
    PLATE_THICKNESS,
)
notch = s3d.at(
    s3d.box("notch", NOTCH_WIDTH, NOTCH_HEIGHT + 2.0, PLATE_THICKNESS + 2.0),
    y=-51.0,
    z=-1.0,
)
s3d.cut(plate, notch)

slot = s3d.at(
    s3d.extrude("slot", s3d.slot(SLOT_STRAIGHT + 2.0 * SLOT_RADIUS, 2.0 * SLOT_RADIUS), PLATE_THICKNESS + 2.0),
    rx=0.0,
    rz=90.0,
    z=-1.0,
)
slots = s3d.at(slot, on=[s3d.Frame((x, y, 0)) for x, y in SLOT_CENTERS])
s3d.cut(plate, slots)

s3d.hole(plate, 2.0 * SMALL_HOLE_RADIUS, on=HOLE_POSITIONS)
s3d.hole(plate, 2.0 * LEFT_MOUNT_RADIUS, on=MOUNT_HOLES[:2])
s3d.hole(plate, 2.0 * RIGHT_MOUNT_RADIUS, on=MOUNT_HOLES[2:])
