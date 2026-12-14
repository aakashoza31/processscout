import sand3d as s3d
import math

HEX_FLAT_DISTANCE = 30.0
HEX_THICKNESS = 15.0
HOLE_DIAMETER = 10.0
CHAMFER_DIST = 1.0
RIB_WIDTH = 4.0
RIB_DEPTH = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 8.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 5.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 3.0
CORNER_COUNTERBORE_OFFSET_FACTOR = 0.75

HEX_CIRCUM_DIA = 2 * HEX_FLAT_DISTANCE / math.sqrt(3)
base = s3d.extrude("Base", s3d.polygon(6, HEX_CIRCUM_DIA), HEX_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
s3d.hole(base, HOLE_DIAMETER)
rib_frames = [s3d.Frame((-8, -4, HEX_THICKNESS)), s3d.Frame((-8, 4, HEX_THICKNESS)), s3d.Frame((-8, 12, HEX_THICKNESS)), s3d.Frame((0, -12, HEX_THICKNESS)), s3d.Frame((0, -4, HEX_THICKNESS)), s3d.Frame((0, 4, HEX_THICKNESS)), s3d.Frame((0, 12, HEX_THICKNESS)), s3d.Frame((8, -12, HEX_THICKNESS)), s3d.Frame((8, -4, HEX_THICKNESS)), s3d.Frame((8, 4, HEX_THICKNESS)), s3d.Frame((8, 12, HEX_THICKNESS))]
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=rib_frames, z=0)
s3d.join(base, ribs)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=HEX_THICKNESS + RIB_HEIGHT)
s3d.join(base, boss)