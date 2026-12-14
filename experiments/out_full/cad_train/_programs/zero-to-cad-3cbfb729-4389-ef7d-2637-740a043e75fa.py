import sand3d as s3d
import math

DUCT_LENGTH = 80.0
HEX_SIDE = 30.0
WALL_THICKNESS = 3.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 20.0
FILLET_RADIUS = 2.5
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 6

outer = s3d.at(s3d.extrude("duct", s3d.polygon(6, HEX_SIDE), DUCT_LENGTH), rz=30)
inner_diameter = (HEX_SIDE * math.cos(math.pi / 6) - 2 * WALL_THICKNESS) / math.cos(math.pi / 6)
cavity = s3d.at(s3d.extrude("cavity", s3d.polygon(6, inner_diameter), DUCT_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS, rz=30)
outer = s3d.cut(outer, cavity)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=DUCT_LENGTH / 2 - BOSS_HEIGHT / 2)
outer = s3d.join(outer, boss)
outer = s3d.fillet(outer, FILLET_RADIUS, edges="top")
outer = s3d.chamfer(outer, CHAMFER_DISTANCE, edges="bottom")
outer = s3d.hole(outer, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HEX_SIDE / 2 - WALL_THICKNESS / 2))