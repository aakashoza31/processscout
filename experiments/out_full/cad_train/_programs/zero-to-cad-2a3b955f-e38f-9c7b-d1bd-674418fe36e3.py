import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CENTRAL_BORE_DIA = 20.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 12.0
CHAMFER_DIM = 1.0
FILLET_RAD = 2.0
RIB_THICK = 4.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
COUNTERBORE_DEPTH = 4.0

def corner_boss(x, y):
    boss = s3d.at(s3d.cylinder("corner boss", BOSS_DIA, BOSS_HEIGHT), x=x, y=y, z=PLATE_THICKNESS)
    return s3d.chamfer(boss, CHAMFER_DIM)

plate = s3d.box("result", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RAD)
bosses = [corner_boss(PLATE_LENGTH / 2, PLATE_WIDTH / 2), corner_boss(-PLATE_LENGTH / 2, PLATE_WIDTH / 2), corner_boss(-PLATE_LENGTH / 2, -PLATE_WIDTH / 2), corner_boss(PLATE_LENGTH / 2, -PLATE_WIDTH / 2)]
s3d.join(plate, bosses)
rib_offset = PLATE_WIDTH / 2 - RIB_SPACING
ribs = s3d.at(s3d.box("rib", PLATE_LENGTH, RIB_THICK, RIB_HEIGHT), on=[s3d.Frame((0, rib_offset, 0)), s3d.Frame((0, -rib_offset, 0))])
s3d.join(plate, ribs)
s3d.hole(plate, CENTRAL_BORE_DIA / 2)