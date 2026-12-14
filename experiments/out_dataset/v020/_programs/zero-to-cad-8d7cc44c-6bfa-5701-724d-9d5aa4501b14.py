import sand3d as s3d
import math

OUTER_DIAMETER = 30.0
LENGTH = 15.0
WALL_THICKNESS = 2.0
BORE_DIAMETER = 5.0
TAP_HOLE_DIAMETER = 3.5
FILLET_RADIUS = 0.3
CHAMFER_DISTANCE = 0.5
SLOT_WIDTH = 4.0
SLOT_DEPTH = 2.0
BOSS_WIDTH = 6.0
BOSS_HEIGHT = 4.0
BOSS_THICKNESS = 1.5

body = s3d.cylinder("Part", OUTER_DIAMETER, LENGTH)
cavity = s3d.at(s3d.cylinder("Interior", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top bottom", angle=30)
s3d.hole(body, BORE_DIAMETER)
s3d.hole(body, TAP_HOLE_DIAMETER, on=s3d.Frame((OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, 0, LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(body, TAP_HOLE_DIAMETER, on=s3d.Frame((-OUTER_DIAMETER / 2 + WALL_THICKNESS / 2, 0, LENGTH / 2), normal=(-1, 0, 0), up=(0, 0, 1)))
BOSS_CENTER_Y = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
boss = s3d.at(s3d.box("Boss", BOSS_WIDTH, BOSS_HEIGHT, BOSS_THICKNESS), x=0, y=BOSS_CENTER_Y, z=LENGTH)
s3d.join(body, boss)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_DEPTH), x=0, y=BOSS_CENTER_Y, z=LENGTH + BOSS_THICKNESS - SLOT_DEPTH / 2)
s3d.cut(body, slot)
s3d.fillet(body, FILLET_RADIUS, edges="all")