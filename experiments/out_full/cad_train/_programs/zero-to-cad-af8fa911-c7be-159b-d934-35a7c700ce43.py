import sand3d as s3d
import math

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 3.0
CURVE_CONTROL_OFFSET = 15.0
HOLE_CLEARANCE_DIAMETER = 7.0
HOLE_SPACING = 12.0
HOLE_COUNT = 5
HOLE_START_X = 20.0
CHAMFER_SIZE = 0.5
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 15.0
POCKET_OFFSET_X = 30.0
POCKET_OFFSET_Y = 40.0
POCKET_DEPTH = 2.0

arc_center_y = (PANEL_HEIGHT**2 + 2 * PANEL_HEIGHT * CURVE_CONTROL_OFFSET - PANEL_WIDTH**2 / 4) / (2 * CURVE_CONTROL_OFFSET + PANEL_HEIGHT)
arc_radius = math.sqrt((PANEL_WIDTH / 2)**2 + (PANEL_HEIGHT - arc_center_y)**2)
arc_start_angle = math.degrees(math.atan2(PANEL_HEIGHT - arc_center_y, PANEL_WIDTH / 2))
arc_end_angle = 180 - arc_start_angle
arc_top = arc_center_y + arc_radius
panel = s3d.extrude("Panel", s3d.poly([(-PANEL_WIDTH / 2, -arc_top / 2), (PANEL_WIDTH / 2, -arc_top / 2), (PANEL_WIDTH / 2, PANEL_HEIGHT - arc_top / 2), s3d.arc(center=(0, arc_center_y - arc_top / 2), r=arc_radius, start=arc_start_angle, end=arc_end_angle)]), PANEL_THICKNESS)
s3d.chamfer(panel, CHAMFER_SIZE)
s3d.hole(panel, HOLE_CLEARANCE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=HOLE_START_X + (HOLE_COUNT - 1) * HOLE_SPACING / 2 - PANEL_WIDTH / 2, y=PANEL_HEIGHT / 2 - arc_top / 2))
s3d.pocket(panel, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=s3d.Frame((POCKET_OFFSET_X - PANEL_WIDTH / 2, POCKET_OFFSET_Y - arc_top / 2, PANEL_THICKNESS)))