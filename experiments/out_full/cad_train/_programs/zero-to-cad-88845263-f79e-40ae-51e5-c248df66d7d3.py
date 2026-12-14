import sand3d as s3d
import math

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 80.0
PANEL_THICKNESS = 4.0
RIB_WIDTH = 80.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 6.0
RIB_NOTCH_RADIUS = 4.0
RIB_NOTCH_DEPTH = 3.0
HOLE_CLEARANCE_DIAMETER = 2.5
HOLE_GRID_SPACING = 25.0
CONNECTOR_HOLE_DIAMETER = 3.0
CONNECTOR_SLOT_LENGTH = 12.0
CONNECTOR_SLOT_WIDTH = 4.0
CONNECTOR_SLOT_SPACING = 20.0
CHAMFER_SIZE = 0.5

panel = s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=PANEL_THICKNESS)
s3d.join(panel, rib)
s3d.pocket(panel, s3d.circle(RIB_NOTCH_RADIUS * 2), depth=RIB_NOTCH_DEPTH, on=panel.face("top"))
hole_frames = s3d.grid(3, 3, HOLE_GRID_SPACING, HOLE_GRID_SPACING * math.sqrt(3) / 2)
hole_frames = [frame.move(x=(row % 2) * HOLE_GRID_SPACING / 2) for row, frame in enumerate(hole_frames)]
s3d.hole(panel, HOLE_CLEARANCE_DIAMETER, on=hole_frames)
slots = s3d.at(s3d.extrude("slot cutter", s3d.rect(CONNECTOR_SLOT_LENGTH, CONNECTOR_SLOT_WIDTH), PANEL_THICKNESS + 2 * CHAMFER_SIZE), on=s3d.grid(4, 1, CONNECTOR_SLOT_SPACING).move(y=PANEL_HEIGHT / 2 - CONNECTOR_SLOT_WIDTH / 2), z=-CHAMFER_SIZE)
s3d.cut(panel, slots)
s3d.chamfer(panel, CHAMFER_SIZE, edges="all", angle=30)