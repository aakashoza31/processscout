import sand3d as s3d
import math
TOTAL_HEIGHT = 60.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 30.0
BASE_THICKNESS = 8.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 25.0
UNDERCUT_DEPTH = 12.0
UNDERCUT_ANGLE = 10.0
CHAMFER_DIM = 1.0
SHAFT_DIA = 8.0
WALL_THICKNESS = 2.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_HEIGHT, chamfer=CHAMFER_DIM), BASE_THICKNESS)
base = s3d.at(base, z=BASE_HEIGHT / 2 + UNDERCUT_DEPTH, rx=90)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_HEIGHT + UNDERCUT_DEPTH)
undercut_outer = BOSS_RADIUS + WALL_THICKNESS + UNDERCUT_DEPTH * math.tan(math.radians(UNDERCUT_ANGLE))
undercut = s3d.cone("Undercut", undercut_outer * 2, UNDERCUT_DEPTH, d2=(BOSS_RADIUS + WALL_THICKNESS) * 2)
part = s3d.join(base, boss, undercut)
s3d.hole(part, SHAFT_DIA, on=s3d.Frame((0, 0, BASE_HEIGHT + UNDERCUT_DEPTH)))