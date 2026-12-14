import sand3d as s3d
import math
PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
FLANGE_WIDTH = 8.0
FLANGE_HEIGHT = 10.0
BOSS_FLAT_TO_FLAT = 30.0
BOSS_HEIGHT = 10.0
M12_DIA = 13.0
COUNTERSINK_DIA = 19.6
COUNTERSINK_ANGLE = 82.0
HOLE_OFFSET = 30.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
CHAMFER_SIZE = 1.0
BOSS_RADIUS = BOSS_FLAT_TO_FLAT / math.sqrt(3.0)
base = s3d.box("Part", PLATE_LENGTH + 2 * FLANGE_WIDTH, PLATE_WIDTH + 2 * FLANGE_WIDTH, PLATE_THICKNESS + FLANGE_HEIGHT)
inner = s3d.box("Flange opening", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.cut(base, inner)
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.join(base, plate)
boss = s3d.at(s3d.extrude("Boss", s3d.polygon(6, BOSS_RADIUS), BOSS_HEIGHT), z=PLATE_THICKNESS + FLANGE_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, M12_DIA, on=s3d.ring(4, HOLE_OFFSET, start=45))
rib1 = s3d.at(s3d.box("Vertical rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), z=RIB_HEIGHT / 2)
rib2 = s3d.at(s3d.box("Horizontal rib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=RIB_HEIGHT / 2)
s3d.join(base, rib1, rib2)
s3d.chamfer(base, CHAMFER_SIZE, angle=45)