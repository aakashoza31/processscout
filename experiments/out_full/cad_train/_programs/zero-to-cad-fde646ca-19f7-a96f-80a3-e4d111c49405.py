import sand3d as s3d
import math

PANEL_WIDTH = 80
PANEL_HEIGHT = 60
PANEL_THICKNESS = 5
HOLE_DIAMETER = 4
HOLE_SPACING = 10
HOLES_PER_ROW = 5
ROW_SPACING = 15
EDGE_CHAMFER = 1
NOTCH_WIDTH = 30
NOTCH_HEIGHT = 10
SLOT_WIDTH = 12
SLOT_HEIGHT = 20

arc_center_y = -25.83
arc_radius = 60.83
arc_angle = math.degrees(math.atan2(20 - arc_center_y, 40))
profile = s3d.poly([(-39, -30), (39, -30), (40, -29), (40, 20), s3d.arc(center=(0, arc_center_y), r=arc_radius, start=arc_angle, end=180-arc_angle), (-40, -29), (-39, -30)])
panel = s3d.extrude("Panel", profile, PANEL_THICKNESS)
s3d.pocket(panel, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=PANEL_THICKNESS, on=s3d.Frame((-PANEL_WIDTH/4, 0, PANEL_THICKNESS)))
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLES_PER_ROW, 2, HOLE_SPACING, ROW_SPACING))