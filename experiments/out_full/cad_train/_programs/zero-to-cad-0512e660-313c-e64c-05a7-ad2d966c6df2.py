import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
VENT_HOLE_DIAMETER = 5.0
VENT_ROWS = 3
VENT_COLS = 4
RIB_WIDTH = 6.0
RIB_DEPTH = 4.0
RIB_LENGTH = 20.0
RIB_ANGLE = 15.0
RIB_SPACING_X = 12.0
RIB_SPACING_Y = 12.0
RIB_ROWS = 3
RIB_COLS = 4
TAB_LENGTH = 20.0
TAB_WIDTH = 10.0
TAB_THICKNESS = 4.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 5.0

plate = s3d.extrude("plate", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.hole(plate, VENT_HOLE_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, BASE_LENGTH / (VENT_COLS + 1), BASE_WIDTH / (VENT_ROWS + 1)))

def rib(x, y):
    return s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_DEPTH), RIB_LENGTH, both=True), x=x, y=y - RIB_LENGTH * math.sin(math.radians(RIB_ANGLE)) / 2, z=BASE_THICKNESS + RIB_LENGTH * math.cos(math.radians(RIB_ANGLE)) / 2, rx=RIB_ANGLE)

ribs = [rib(x, y) for x in (-18, -6, 6, 18) for y in (-12, 0, 12)]
s3d.join(plate, ribs)

tabs = s3d.at(s3d.extrude("tab", s3d.rect(TAB_THICKNESS, TAB_LENGTH), TAB_WIDTH, both=True), on=s3d.grid(2, 1, BASE_LENGTH + TAB_THICKNESS), z=BASE_THICKNESS / 2)
s3d.join(plate, tabs)

boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS + RIB_LENGTH * math.cos(math.radians(RIB_ANGLE)))
s3d.join(plate, boss)