import sand3d as s3d
import math

INNER_RADIUS_TOP = 15.0
THICKNESS = 8.0
CONE_ANGLE_DEG = 20.0
OUTER_RADIUS = 30.0
FILLET_RADIUS = 2.0
BOSS_RADIUS = 4.0
BOSS_HEIGHT = 6.0
BOSS_COUNT = 3

bore_bottom_radius = INNER_RADIUS_TOP - (THICKNESS / 2) * math.tan(math.radians(CONE_ANGLE_DEG))
bore_taper_deg = math.degrees(math.atan(math.tan(math.radians(CONE_ANGLE_DEG)) / 2))
retainer = s3d.cylinder("Retainer", 2 * OUTER_RADIUS, THICKNESS)
bore = s3d.extrude("tapered bore", s3d.circle(2 * bore_bottom_radius), THICKNESS, taper=bore_taper_deg)
s3d.cut(retainer, bore)
s3d.fillet(retainer, FILLET_RADIUS, edges="top")
bosses = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), on=s3d.ring(BOSS_COUNT, OUTER_RADIUS))
s3d.join(retainer, bosses)
s3d.transform(retainer, x=-2.024)