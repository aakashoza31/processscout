import sand3d as s3d
import math

CAP_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
FILLET_RADIUS = 2.0
VENT_DIAMETER = 15.0
FLANGE_WIDTH = 8.0
FLANGE_THICKNESS = 3.0
FLANGE_HEIGHT = 4.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 10.0
POCKET_HEIGHT = 4.0

bottom_outer_radius = CAP_DIAMETER / 2
top_outer_radius = bottom_outer_radius - WALL_THICKNESS
flange_offset = bottom_outer_radius - WALL_THICKNESS - FLANGE_WIDTH / 2
wall_slope = (bottom_outer_radius - top_outer_radius) / CAP_HEIGHT
normal_wall_offset = WALL_THICKNESS / math.sqrt(1 + wall_slope ** 2)
cavity_bottom_z = WALL_THICKNESS
cavity_top_z = CAP_HEIGHT - WALL_THICKNESS
cavity_height = cavity_top_z - cavity_bottom_z
cavity_bottom_radius = bottom_outer_radius - WALL_THICKNESS
cavity_top_radius = bottom_outer_radius - wall_slope * cavity_top_z - normal_wall_offset
cutter_extra_depth = WALL_THICKNESS * 2
cutter_bottom_z = -WALL_THICKNESS
cutter_height = CAP_HEIGHT + cutter_extra_depth
pocket_cutter_bottom_z = CAP_HEIGHT - POCKET_HEIGHT
pocket_cutter_height = POCKET_HEIGHT + WALL_THICKNESS

body = s3d.extrude("Cap", s3d.circle(CAP_DIAMETER), CAP_HEIGHT, taper=math.degrees(math.atan(wall_slope)))
flanges = s3d.at(s3d.box("flange", FLANGE_WIDTH, FLANGE_THICKNESS, FLANGE_HEIGHT), on=[s3d.Frame((flange_offset, 0, 0)), s3d.Frame((-flange_offset, 0, 0)), s3d.Frame((0, flange_offset, 0)), s3d.Frame((0, -flange_offset, 0))])
s3d.join(body, flanges)
s3d.fillet(body, FILLET_RADIUS, edges="all")
cavity = s3d.extrude("cavity", s3d.circle(cavity_bottom_radius * 2), cavity_height, taper=math.degrees(math.atan((cavity_bottom_radius-cavity_top_radius)/cavity_height)))
cavity = s3d.at(cavity, z=cavity_bottom_z)
s3d.cut(body, cavity)
vent = s3d.at(s3d.cylinder("vent cutter", VENT_DIAMETER, cutter_height), z=cutter_bottom_z)
s3d.cut(body, vent)
pocket = s3d.at(s3d.box("pocket cutter", POCKET_WIDTH, POCKET_DEPTH, pocket_cutter_height), z=pocket_cutter_bottom_z)
s3d.cut(body, pocket)