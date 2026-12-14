import sand3d as s3d
import math

BASE_SIZE = 60.0
BASE_THICKNESS = 8.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 20.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
TAP_DIAMETER = 4.2
HOLE_DEPTH = 6.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 15.0
BOSS_NOTCH_WIDTH = 4.0
BOSS_NOTCH_HEIGHT = 3.0

base = s3d.box("Base", BASE_SIZE, BASE_SIZE, BASE_THICKNESS)
ribs = s3d.at(
    s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT),
    on=s3d.grid(2, 2, BASE_SIZE - RIB_WIDTH, BASE_SIZE - RIB_THICKNESS),
    z=BASE_THICKNESS,
)
s3d.join(base, ribs)
boss_x = BASE_SIZE / 4
boss_y = BASE_SIZE / 4
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_x, y=boss_y)
s3d.join(base, boss)
notch = s3d.at(s3d.box("Boss notch cutter", BOSS_NOTCH_WIDTH, BOSS_NOTCH_HEIGHT, BASE_THICKNESS + BOSS_HEIGHT), x=boss_x, y=boss_y, z=BOSS_HEIGHT / 2)
s3d.cut(base, notch)
s3d.hole(base, TAP_DIAMETER, depth=HOLE_DEPTH, on=(0, 0))
s3d.chamfer(base, CHAMFER_SIZE, angle=1)
