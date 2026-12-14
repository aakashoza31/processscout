import sand3d as s3d

HUB_WIDTH = 30.0
HUB_LENGTH = 20.0
PLATE_LENGTH = 60.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 10.0
SLOT_WIDTH = PLATE_WIDTH / 3.0
SLOT_LENGTH = PLATE_LENGTH / 2.0
HOLE_DIAMETER = 5.0
HOLE_PITCH = 20.0
CHAMFER_DIST = 1.0

hub = s3d.at(s3d.box("hub", HUB_WIDTH, HUB_WIDTH, HUB_LENGTH), z=HUB_LENGTH)
def make_plate():
    plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_THICKNESS, PLATE_WIDTH, chamfer=CHAMFER_DIST), PLATE_LENGTH), x=HUB_WIDTH / 2 + PLATE_THICKNESS / 2)
    slot = s3d.at(s3d.box("slot", PLATE_THICKNESS + PLATE_THICKNESS / 100, SLOT_WIDTH, SLOT_LENGTH), x=HUB_WIDTH / 2 + PLATE_THICKNESS / 2, z=(PLATE_LENGTH - SLOT_LENGTH) / 2)
    s3d.cut(plate, slot)
    s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame((20, -10, 20), normal=(1, 0, 0)), s3d.Frame((20, 10, 20), normal=(1, 0, 0)), s3d.Frame((20, -10, 40), normal=(1, 0, 0)), s3d.Frame((20, 10, 40), normal=(1, 0, 0))])
    return plate

plate = make_plate()
plate_y = s3d.transform(s3d.copy(plate), rz=90)
plate_opposite_x = s3d.transform(s3d.copy(plate), rz=180)
plate_opposite_y = s3d.transform(s3d.copy(plate), rz=270)
s3d.join(hub, plate, plate_y, plate_opposite_x, plate_opposite_y)