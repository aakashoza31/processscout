import sand3d as s3d
import math

CAP_OUTER_RADIUS = 30.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 14.0
SLOT_DEPTH = WALL_THICKNESS * 1.5
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = WALL_THICKNESS * 0.8
RIB_COUNT = 6

cap = s3d.cylinder("Cap", CAP_OUTER_RADIUS * 2, CAP_HEIGHT)
s3d.chamfer(cap, CHAMFER_DISTANCE, edges="bottom")
s3d.fillet(cap, FILLET_RADIUS, edges="top")
cavity = s3d.at(s3d.cylinder("Cavity", 2 * (CAP_OUTER_RADIUS - WALL_THICKNESS), CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(cap, boss)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH + WALL_THICKNESS), z=CAP_HEIGHT - SLOT_DEPTH - WALL_THICKNESS / 2)
s3d.cut(cap, slot)
s3d.hole(cap, HOLE_DIAMETER, depth=CAP_HEIGHT + 2 * WALL_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, WALL_THICKNESS), x=BOSS_RADIUS + WALL_THICKNESS / 2 - RIB_THICKNESS / 2, z=WALL_THICKNESS / 2, anchor="center")
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, BOSS_RADIUS + WALL_THICKNESS / 2))
s3d.join(cap, ribs)