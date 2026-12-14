import sand3d as s3d
import math

OUTER_FLAT_TO_FLAT = 60.0
WALL_THICKNESS = 2.0
FLANGE_THICKNESS = 8.0
INNER_FILLET_RADIUS = 3.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 3.2
HOLE_PITCH_RADIUS = OUTER_FLAT_TO_FLAT / math.sqrt(3) - WALL_THICKNESS - 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
BOSS_DIAMETER = 8.0
BOSS_HEIGHT = 4.0

plate = s3d.extrude("hexagonal flange", s3d.polygon(6, OUTER_FLAT_TO_FLAT / math.cos(math.pi / 6)), FLANGE_THICKNESS)
plate = s3d.at(plate, rz=30, z=BOSS_HEIGHT)
s3d.fillet(plate, INNER_FILLET_RADIUS, edges="side")
s3d.chamfer(plate, CHAMFER_SIZE, edges="top bottom")
rib = s3d.box("underside rib", RIB_WIDTH, RIB_HEIGHT, WALL_THICKNESS)
rib = s3d.at(rib, y=-FLANGE_THICKNESS / 2, z=BOSS_HEIGHT - WALL_THICKNESS)
s3d.join(plate, rib)
boss = s3d.cylinder("underside boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=0)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(6, HOLE_PITCH_RADIUS).move(z=BOSS_HEIGHT), depth=FLANGE_THICKNESS + 2 * WALL_THICKNESS)