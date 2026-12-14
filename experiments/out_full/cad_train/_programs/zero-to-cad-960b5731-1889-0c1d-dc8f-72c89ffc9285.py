import sand3d as s3d
import math
OUTER_RADIUS = 40.0
WALL_THICKNESS = 10.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 15.0
DRAFT_EXTRA = 1.0
HOLE_DIAMETER = 3.3
HOLE_DEPTH = WALL_THICKNESS + BOSS_HEIGHT
CHAMFER_SIZE = 0.5
RIB_WIDTH = 5.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 3.0
DRAFT_ANGLE = math.degrees(math.atan(DRAFT_EXTRA / WALL_THICKNESS))
base = s3d.at(s3d.extrude("Part", s3d.polygon(6, OUTER_RADIUS), WALL_THICKNESS, taper=-DRAFT_ANGLE), z=RIB_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=RIB_HEIGHT + WALL_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=base.face("top"))
rib = s3d.at(s3d.box("Underside rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=0)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_SIZE, angle=45)