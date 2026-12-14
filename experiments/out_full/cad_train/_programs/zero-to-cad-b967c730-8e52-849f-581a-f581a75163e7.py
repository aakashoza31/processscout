import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 4.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 2.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
EDGE_CHAMFER = 1.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0
COUNTERBORE_DIA = 6.0
COUNTERBORE_DEPTH = 2.0

plate = s3d.at(s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=RIB_HEIGHT)
ribs_y = s3d.at(s3d.box("horizontal ribs", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 6, 0, RIB_SPACING))
ribs_x = s3d.at(s3d.box("vertical ribs", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), on=s3d.grid(8, 1, RIB_SPACING, 0))
s3d.join(plate, ribs_y, ribs_x)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 3, HOLE_SPACING_X, HOLE_SPACING_Y))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=RIB_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, COUNTERBORE_DIA, depth=COUNTERBORE_DEPTH, on=(0, 0), cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))
s3d.chamfer(plate, EDGE_CHAMFER, angle=30)