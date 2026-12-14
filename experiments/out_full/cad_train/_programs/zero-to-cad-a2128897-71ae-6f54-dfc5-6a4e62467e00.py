import sand3d as s3d
import math

PLATE_WIDTH = 80
PLATE_HEIGHT = 60
PLATE_THICKNESS = 8
HEX_BOSS_FLAT_TO_FLAT = 30
HEX_BOSS_HEIGHT = 12
HOLE_DIAMETER = 6
HOLE_RING_RADIUS = 25
EDGE_FILLET_RADIUS = 3
BOSS_CHAMFER = 1.5
RIB_WIDTH = 10
RIB_HEIGHT = 20
RIB_THICKNESS = 3
RIB_SPACING = 25

plate = s3d.box("Part", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="side")
boss = s3d.extrude("boss", s3d.polygon(6, HEX_BOSS_FLAT_TO_FLAT * 2 / math.sqrt(3)), HEX_BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.chamfer(boss, BOSS_CHAMFER)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(6, HOLE_RING_RADIUS), depth=PLATE_THICKNESS + HEX_BOSS_HEIGHT)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(2, 1, RIB_SPACING))
ribs = s3d.at(ribs, z=-RIB_THICKNESS)
s3d.join(plate, ribs)