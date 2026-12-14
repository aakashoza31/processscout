import sand3d as s3d
import math

CAP_OUTER_RADIUS = 30
CAP_HEIGHT = 20
WALL_THICKNESS = 2
DRAFT_ANGLE_DEG = 2
BOSS_DIAMETER = 10
BOSS_HEIGHT = 8
BOSS_HOLE_DIAMETER = 4
NUM_BOSSES = 3
CHAMFER_DIST = 0.5

cavity_radius = CAP_OUTER_RADIUS - WALL_THICKNESS - 5
inner_bottom_radius = CAP_OUTER_RADIUS + WALL_THICKNESS * math.tan(math.radians(DRAFT_ANGLE_DEG)) - WALL_THICKNESS / math.cos(math.radians(DRAFT_ANGLE_DEG))
inner_top_radius = CAP_OUTER_RADIUS + (CAP_HEIGHT - WALL_THICKNESS) * math.tan(math.radians(DRAFT_ANGLE_DEG)) - WALL_THICKNESS / math.cos(math.radians(DRAFT_ANGLE_DEG))
inner_taper = -math.degrees(math.atan((inner_top_radius - inner_bottom_radius) / (CAP_HEIGHT - 2 * WALL_THICKNESS)))

cap = s3d.extrude("Cap", s3d.circle(2 * CAP_OUTER_RADIUS), CAP_HEIGHT, taper=-DRAFT_ANGLE_DEG)
cap = s3d.at(cap, x=-1.676)
interior = s3d.extrude("Shell interior", s3d.circle(2 * inner_bottom_radius), CAP_HEIGHT - 2 * WALL_THICKNESS, taper=inner_taper)
interior = s3d.at(interior, x=-1.676, z=WALL_THICKNESS)
s3d.cut(cap, interior)

bosses = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), on=s3d.ring(NUM_BOSSES, CAP_OUTER_RADIUS - WALL_THICKNESS / 2).move(x=-1.676))
s3d.join(cap, bosses)
cavity = s3d.extrude("Bottom cavity", s3d.circle(2 * cavity_radius), CAP_HEIGHT / 2)
cavity = s3d.at(cavity, x=-1.676)
s3d.cut(cap, cavity)
s3d.hole(cap, BOSS_HOLE_DIAMETER, on=s3d.ring(NUM_BOSSES, CAP_OUTER_RADIUS - WALL_THICKNESS / 2).move(x=-1.676))
s3d.chamfer(cap, CHAMFER_DIST, edges="top", angle=30)
