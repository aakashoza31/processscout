import sand3d as s3d
import math

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
CORNER_RADIUS = 8.0
HOLE_DIAMETER_M5 = 5.0
BLIND_HOLE_DEPTH = 4.0
CONNECTOR_SLOT_WIDTH = 6.0
CONNECTOR_SLOT_HEIGHT = 12.0
SLOT_SPACING = 15.0
NUM_SLOTS = 3
NUM_BLIND_HOLES = 6
HOLE_SPACING = 12.0
CHAMFER_DISTANCE = 0.8

arc_radius = math.sqrt(2) * CORNER_RADIUS / 2
panel = s3d.extrude("Panel", s3d.poly([
    (-PANEL_WIDTH / 2, -PANEL_HEIGHT / 2),
    (PANEL_WIDTH / 2, -PANEL_HEIGHT / 2),
    (PANEL_WIDTH / 2, PANEL_HEIGHT / 2 - CORNER_RADIUS),
    s3d.arc(center=(PANEL_WIDTH / 2 - CORNER_RADIUS / 2, PANEL_HEIGHT / 2 - CORNER_RADIUS / 2), r=arc_radius, start=-45, end=135),
    (-PANEL_WIDTH / 2 + CORNER_RADIUS, PANEL_HEIGHT / 2),
    s3d.arc(center=(-PANEL_WIDTH / 2 + CORNER_RADIUS / 2, PANEL_HEIGHT / 2 - CORNER_RADIUS / 2), r=arc_radius, start=45, end=225),
]), PANEL_THICKNESS)
s3d.hole(panel, HOLE_DIAMETER_M5, depth=BLIND_HOLE_DEPTH, on=s3d.grid(1, NUM_BLIND_HOLES, HOLE_SPACING).move(y=-PANEL_HEIGHT / 2 + 15.0).move(z=PANEL_THICKNESS))
slots = s3d.extrude("slot cutter", s3d.rect(CONNECTOR_SLOT_WIDTH, CONNECTOR_SLOT_HEIGHT), PANEL_THICKNESS * 3)
s3d.cut(panel, s3d.at(slots, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING).move(x=-PANEL_WIDTH / 2 + 20.0)))
s3d.chamfer(panel, CHAMFER_DISTANCE, edges="top")