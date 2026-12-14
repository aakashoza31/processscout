import sand3d as s3d
import math

CAP_HEIGHT = 30.0
OUTER_RADIUS = 40.0
DRAFT_ANGLE = 5.0
WALL_THICKNESS = 3.0
CHAMFER_DISTANCE = 0.7
RIDGE_HEIGHT = 2.0
RIDGE_CLEARANCE = 0.5
VENT_HOLE_DIAMETER = 4.0
VENT_HOLE_COUNT = 6
TAB_WIDTH = 6.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 2.0
TAB_COUNT = 6

outer_top_radius = OUTER_RADIUS + CAP_HEIGHT * math.tan(math.radians(DRAFT_ANGLE))
inner_cavity_radius_at_top = outer_top_radius - WALL_THICKNESS
ridge_radius = inner_cavity_radius_at_top - RIDGE_CLEARANCE
inner_cavity_radius_at_bottom = OUTER_RADIUS - WALL_THICKNESS
vent_radius = OUTER_RADIUS - WALL_THICKNESS - 5.0
tab_center_radius = OUTER_RADIUS + TAB_THICKNESS / 2

cap = s3d.extrude("cap", s3d.circle(2 * OUTER_RADIUS), CAP_HEIGHT, taper=-DRAFT_ANGLE)
cavity = s3d.extrude("cavity", s3d.circle(2 * inner_cavity_radius_at_bottom), CAP_HEIGHT, taper=-DRAFT_ANGLE)
s3d.cut(cap, cavity)
ridge = s3d.at(s3d.cylinder("ridge", 2 * ridge_radius, RIDGE_HEIGHT), z=CAP_HEIGHT - RIDGE_HEIGHT)
s3d.join(cap, ridge)
s3d.hole(cap, VENT_HOLE_DIAMETER, on=s3d.ring(VENT_HOLE_COUNT, vent_radius).move(z=CAP_HEIGHT - WALL_THICKNESS))
tab = s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), TAB_THICKNESS)
tabs = s3d.at(tab, on=s3d.ring(TAB_COUNT, tab_center_radius).move(z=CAP_HEIGHT))
s3d.join(cap, tabs)
s3d.chamfer(cap, CHAMFER_DISTANCE, angle=30)
