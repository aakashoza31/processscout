import sand3d as s3d
import math

RIM_OUTER_RADIUS = 46.99
RIM_INNER_RADIUS = 39.37
BOSS_RADIUS = 16.51
HOLE_RADIUS = 11.0109
BOSS_SPACING_Y = 30.48
BOSS_X = 26.4
THICKNESS = 6.35
SKETCH_OFFSET = 25.4

boss_centers = [(0, 0), (-BOSS_X, BOSS_SPACING_Y / 2), (BOSS_X, BOSS_SPACING_Y / 2), (0, -BOSS_SPACING_Y)]
spoke_length = math.hypot(BOSS_X, BOSS_SPACING_Y / 2)

rim = s3d.extrude("wheel", s3d.circle(RIM_OUTER_RADIUS * 2), THICKNESS)
s3d.hole(rim, RIM_INNER_RADIUS * 2, depth=THICKNESS)
bosses = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, THICKNESS), on=[s3d.Frame((x, y, 0)) for x, y in boss_centers])
s3d.join(rim, bosses)
web = s3d.box("web", spoke_length, 12.0, THICKNESS)
webs = s3d.at(web, on=[s3d.Frame((-BOSS_X / 2, BOSS_SPACING_Y / 4, 0)).turn(rz=150), s3d.Frame((BOSS_X / 2, BOSS_SPACING_Y / 4, 0)).turn(rz=30), s3d.Frame((0, -BOSS_SPACING_Y / 2, 0)).turn(rz=-90)])
s3d.join(rim, webs)
s3d.hole(rim, HOLE_RADIUS * 2, on=[s3d.Frame((x, y, 0)) for x, y in boss_centers])
s3d.fillet(rim, 1.27, edges="all")