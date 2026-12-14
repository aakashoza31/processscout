import sand3d as s3d
import math

INNER_RADIUS = 20.0
OUTER_RADIUS = 45.0
WEB_HEIGHT = 30.0
WEB_CURVE_RADIUS = 10.0
SET_SCREW_OFFSET_RADIUS = 30.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_CBORE_DIAMETER = 8.0
SET_SCREW_CBORE_DEPTH = 4.0
TAB_LENGTH = 20.0
TAB_WIDTH = 15.0
TAB_THICKNESS = 5.0
TAB_VERTICAL_POSITION = 15.0
CHAMFER = 0.5

arc_mid_x = (INNER_RADIUS + OUTER_RADIUS) / 2
arc_mid_z = WEB_HEIGHT + WEB_CURVE_RADIUS
arc_center_z = (arc_mid_z * 2 - ((arc_mid_x - INNER_RADIUS) ** 2 + arc_mid_z ** 2 - WEB_HEIGHT ** 2) / (2 * (arc_mid_z - WEB_HEIGHT))) / 2
arc_radius = arc_mid_z - arc_center_z
arc_start = math.degrees(math.atan2(WEB_HEIGHT - arc_center_z, INNER_RADIUS - arc_mid_x))
arc_end = math.degrees(math.atan2(WEB_HEIGHT - arc_center_z, OUTER_RADIUS - arc_mid_x))
web_profile = s3d.poly([(INNER_RADIUS, 0), (INNER_RADIUS, WEB_HEIGHT), s3d.arc(center=(arc_mid_x, arc_center_z), r=arc_radius, start=arc_start, end=arc_end), (OUTER_RADIUS, 0)])
web = s3d.revolve("web", web_profile)
s3d.hole(web, SET_SCREW_DIAMETER, on=(SET_SCREW_OFFSET_RADIUS, 0), depth=WEB_HEIGHT + 2 * CHAMFER, cbore=(SET_SCREW_CBORE_DIAMETER, SET_SCREW_CBORE_DEPTH))
tab_offset_x = OUTER_RADIUS - TAB_LENGTH / 2 + 2.0
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS), x=tab_offset_x - INNER_RADIUS, z=TAB_VERTICAL_POSITION - TAB_THICKNESS / 2)
web = s3d.join(web, tab)
s3d.chamfer(web, CHAMFER, angle=30.0)