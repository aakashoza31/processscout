import sand3d as s3d
import math

OVERALL_DIA = 50.0
WALL_T = 3.0
CAP_H = 20.0
CENTRAL_HOLE_D = 20.0
RECESS_DEPTH = 5.0
FILLET_R = 0.25
CHAMFER_D = 0.5
BOSS_R = 2.0
BOSS_H = WALL_T
TAB_W = 12.0
TAB_H = 8.0
OUTER_R = OVERALL_DIA / 2.0
INNER_R = OUTER_R - WALL_T
RADIUS_FOR_BOSS = INNER_R - BOSS_R - 2

body = s3d.extrude("Cap", s3d.circle(OVERALL_DIA), CAP_H)
tab = s3d.at(s3d.box("tab", TAB_W, TAB_H, CAP_H), x=OUTER_R, z=0)
s3d.join(body, tab)
cavity_h = CAP_H - 2 * WALL_T
cavity = s3d.at(s3d.cylinder("cavity", INNER_R * 2, cavity_h), z=WALL_T)
s3d.cut(body, cavity)
s3d.hole(body, CENTRAL_HOLE_D, on=s3d.Frame((0, 0, CAP_H)), depth=RECESS_DEPTH)
bosses = s3d.at(s3d.cylinder("boss", BOSS_R * 2, BOSS_H), on=s3d.ring(6, RADIUS_FOR_BOSS).offset(CAP_H))
s3d.join(body, bosses)
s3d.fillet(body, FILLET_R, edges="all")