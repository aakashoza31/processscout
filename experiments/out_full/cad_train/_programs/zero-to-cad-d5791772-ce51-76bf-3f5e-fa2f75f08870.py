import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 6.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 6.0
SLOT_ANGLE = 45.0
CHAMFER_DISTANCE = 0.75
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
CENTER_HOLE_RADIUS = 8.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, CENTER_HOLE_RADIUS * 2)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_OFFSET_X * 2, HOLE_OFFSET_Y * 2))
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2)
s3d.cut(plate, s3d.at(slot, z=-1, rz=SLOT_ANGLE), s3d.at(s3d.copy(slot), z=-1, rz=-SLOT_ANGLE))

def rib(x):
    return s3d.at(s3d.box("Rib", RIB_THICKNESS, PLATE_HEIGHT - 20, RIB_HEIGHT), x=x)

s3d.join(plate, rib(-PLATE_WIDTH / 2 + RIB_SPACING / 2), rib(-PLATE_WIDTH / 2 + RIB_SPACING / 2 + RIB_SPACING), rib(-PLATE_WIDTH / 2 + RIB_SPACING / 2 + 2 * RIB_SPACING))
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)