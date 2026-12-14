import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 40.0
BRACKET_THICKNESS = 8.0
SPLIT_GAP = 3.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
MOUNTING_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_SPACING = 30.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
RIB_LENGTH = 20.0

HALF_WIDTH = (BRACKET_WIDTH - SPLIT_GAP) / 2.0
HALF_OFFSET = HALF_WIDTH / 2.0 + SPLIT_GAP / 2.0

def half_plate(x):
    plate = s3d.extrude("bracket half", s3d.rect(HALF_WIDTH, BRACKET_HEIGHT, chamfer=MOUNTING_CHAMFER), BRACKET_THICKNESS)
    return s3d.at(plate, x=x, z=1)

left = half_plate(-HALF_OFFSET)
right = half_plate(HALF_OFFSET)
s3d.join(left, right)
boss = s3d.at(s3d.cylinder("central boss", BOSS_DIAMETER, BOSS_HEIGHT), z=1)
s3d.join(left, boss)
rib = s3d.at(s3d.box("reinforcing rib", RIB_LENGTH, RIB_THICKNESS, RIB_WIDTH), x=RIB_LENGTH/2, y=-BRACKET_HEIGHT/2+RIB_WIDTH/2)
s3d.join(left, rib)
s3d.hole(left, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))