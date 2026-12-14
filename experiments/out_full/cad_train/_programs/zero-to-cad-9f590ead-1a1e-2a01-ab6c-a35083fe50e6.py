import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = PLATE_THICKNESS - 2.0
CHAMFER_DISTANCE = 2.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
RIB_LENGTH = PLATE_LENGTH - 20.0

part = s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(part, CHAMFER_DISTANCE)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(part, boss)
ribs = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 2, 0, PLATE_WIDTH - RIB_WIDTH))
side_ribs = s3d.at(s3d.box("Side rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(2, 1, PLATE_LENGTH - RIB_WIDTH))
s3d.at(ribs, y=0, z=PLATE_THICKNESS)
s3d.at(side_ribs, y=0, z=PLATE_THICKNESS)
s3d.join(part, ribs, side_ribs)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[( -15, 0, BOSS_HEIGHT), (15, 0, BOSS_HEIGHT)])