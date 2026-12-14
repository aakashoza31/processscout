import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
EDGE_CHAMFER = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 12.0
RIB_SPACING = 8.0
EDGE_OFFSET = 5.0
HOLE_DIAMETER = 5.0
HOLE_CLEARANCE = 12.0
HOLE_MARGIN = 10.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
LIP_HEIGHT = 3.0
LIP_WIDTH = 15.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
plate = s3d.at(plate, z=RIB_HEIGHT, y=0.625)
ribs = s3d.at(s3d.box("ribs", RIB_THICKNESS, PLATE_WIDTH - 2 * EDGE_OFFSET, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_THICKNESS + RIB_SPACING), z=0, y=0.625)
plate = s3d.join(plate, ribs)
hole_frames = s3d.grid(6, 4, HOLE_CLEARANCE, HOLE_CLEARANCE).move(y=-1.375)
plate = s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
plate = s3d.join(plate, boss)
lip = s3d.at(s3d.box("lip", LIP_HEIGHT, PLATE_THICKNESS / 2, LIP_WIDTH), y=-PLATE_WIDTH / 2 - PLATE_THICKNESS / 4 + 0.625, z=RIB_HEIGHT - PLATE_THICKNESS / 2)
plate = s3d.join(plate, lip)