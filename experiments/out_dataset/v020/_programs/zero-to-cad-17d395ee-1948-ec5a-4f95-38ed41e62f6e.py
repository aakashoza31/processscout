import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 3.0
HEIGHT = 50.0
FIN_HEIGHT = 12.0
FIN_THICKNESS = 4.0
FIN_COUNT = 6
CHAMFER_SIZE = 1.0
OPENING_WIDTH = 20.0
OPENING_HEIGHT = 30.0
OPENING_DEPTH = WALL_THICKNESS + 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_PATTERN_RADIUS = 30.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 8.0
BOSS_OFFSET = 2.0
RIB_WIDTH = 25.0
RIB_HEIGHT = HEIGHT
RIB_THICKNESS = 2.0
outer_radius = OUTER_DIAMETER / 2
body = s3d.cylinder("body", OUTER_DIAMETER, HEIGHT)
s3d.cut(body, s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
fin = s3d.at(s3d.box("fin", FIN_HEIGHT, FIN_THICKNESS, HEIGHT), x=outer_radius + FIN_HEIGHT / 2 - 0.5, z=0)
fins = s3d.at(fin, on=s3d.ring(FIN_COUNT, 0))
s3d.join(body, fins)
opening = s3d.at(s3d.box("opening cutter", OPENING_WIDTH, OPENING_DEPTH, OPENING_HEIGHT), x=outer_radius - OPENING_DEPTH / 2, z=(HEIGHT - OPENING_HEIGHT) / 2)
s3d.chamfer(opening, CHAMFER_SIZE, edges="all")
s3d.cut(body, opening)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_PATTERN_RADIUS).move(z=HEIGHT))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BOSS_OFFSET)
s3d.join(body, boss)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=outer_radius - WALL_THICKNESS - RIB_THICKNESS / 2 - 0.5)
s3d.join(body, rib)