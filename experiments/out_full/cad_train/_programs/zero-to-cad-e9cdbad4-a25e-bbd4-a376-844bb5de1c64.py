import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
CHAMFER_ANGLE = 30.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 15.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 5.0

chamfer_distance = PLATE_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE))
boolean_clearance = PLATE_THICKNESS / 100.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=chamfer_distance), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=plate.face("bottom"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, PLATE_WIDTH - 2 * RIB_OFFSET, RIB_HEIGHT), z=PLATE_THICKNESS, on=s3d.grid(1, 2, 0, 2 * RIB_OFFSET))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))