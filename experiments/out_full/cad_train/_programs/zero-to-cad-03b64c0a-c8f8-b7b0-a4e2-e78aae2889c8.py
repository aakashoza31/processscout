import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CUT_LENGTH = 40.0
CUT_WIDTH = 30.0
CUT_CORNER_FILLET = 1.5
HOLE_DIAMETER = 4.0
HOLE_MARGIN = 10.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 3.0
RIB_SPACING = 10.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 4.0
CHAMFER_SIZE = 0.5
plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(CUT_LENGTH, CUT_WIDTH, r=CUT_CORNER_FILLET), PLATE_THICKNESS + 0.2)
s3d.at(opening, z=-0.1)
s3d.cut(plate, opening)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, PLATE_WIDTH - 2 * HOLE_MARGIN, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING), z=0)
s3d.join(plate, ribs)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_MARGIN, PLATE_WIDTH - 2 * HOLE_MARGIN))
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)