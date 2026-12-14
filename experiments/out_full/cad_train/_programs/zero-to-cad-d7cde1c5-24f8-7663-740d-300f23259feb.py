import sand3d as s3d
import math

BOSS_FLAT_TO_FLAT = 40.0
BOSS_HEIGHT = 25.0
WALL_THICKNESS = 4.0
SOCKET_DEPTH = 8.0
SOCKET_FLAT_TO_FLAT = 22.0
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 15.0
RELIEF_RADIUS = 1.5
ARC_BLOCK_OUTER_DIAMETER = 80.0
ARC_BLOCK_WIDTH = 30.0
ARC_BLOCK_HEIGHT = 12.0
ARC_BLOCK_THICKNESS = 4.0
ARC_BLOCK_CHAMFER = 0.5
EDGE_CHAMFER = 0.75
TOP_CHAMFER = 0.5

boss = s3d.extrude("Boss", s3d.polygon(6, BOSS_FLAT_TO_FLAT * 2 / (3 ** 0.5)), BOSS_HEIGHT)
s3d.pocket(boss, s3d.polygon(6, SOCKET_FLAT_TO_FLAT * 2 / (3 ** 0.5)), depth=SOCKET_DEPTH, on=boss.face("bottom"))
s3d.pocket(boss, s3d.circle(BLIND_HOLE_DIAMETER), depth=BLIND_HOLE_DEPTH, on=boss.face("bottom"))

half_chord = ARC_BLOCK_WIDTH / 2
sagitta = math.sqrt((ARC_BLOCK_OUTER_DIAMETER / 2) ** 2 - half_chord ** 2)
center = (half_chord, sagitta)
start = math.degrees(math.atan2(-sagitta, -half_chord))
end = math.degrees(math.atan2(-sagitta, half_chord))
outer = ARC_BLOCK_OUTER_DIAMETER / 2 + ARC_BLOCK_THICKNESS / 2
inner = ARC_BLOCK_OUTER_DIAMETER / 2 - ARC_BLOCK_THICKNESS / 2
arc_profile = s3d.poly([
    s3d.arc(center=center, r=outer, start=start, end=end),
    (ARC_BLOCK_WIDTH, 0),
    s3d.arc(center=center, r=inner, start=end, end=start),
    (0, 0),
])
arc_tool = s3d.extrude("ArcCutter", arc_profile, ARC_BLOCK_HEIGHT)
arc_tool = s3d.at(arc_tool, x=BOSS_FLAT_TO_FLAT / (3 ** 0.5) - ARC_BLOCK_THICKNESS / 2, z=-ARC_BLOCK_HEIGHT / 2, rz=30)
s3d.cut(boss, arc_tool)
s3d.chamfer(boss, EDGE_CHAMFER, angle=30)
s3d.chamfer(boss, TOP_CHAMFER, edges="top", angle=60)