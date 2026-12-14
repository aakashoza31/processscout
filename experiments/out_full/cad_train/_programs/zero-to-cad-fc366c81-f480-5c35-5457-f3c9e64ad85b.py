import sand3d as s3d
import math

PANEL_WIDTH = 100
PANEL_HEIGHT = 60
PANEL_THICKNESS = 5
TAB_HEIGHT = 12
HOLE_DIAMETER = 3
HOLE_SPACING = 12
HOLE_COUNT = 8
MOUNT_HOLE_DIAMETER = 4
MOUNT_OFFSET = 10
SLOT_WIDTH = 20
SLOT_HEIGHT = 5
RIB_WIDTH = 4
RIB_HEIGHT = 3
CHAMFER_DISTANCE = 1

arc_radius = math.sqrt(2 * (TAB_HEIGHT / 2) ** 2)
arc_cx = PANEL_WIDTH / 2 + TAB_HEIGHT / 2
arc_cy = PANEL_HEIGHT / 2 - TAB_HEIGHT / 2
arc_start = 225
arc_end = 495
x_shift = (arc_cx + arc_radius - PANEL_WIDTH / 2) / 2
panel = s3d.extrude("BasePanel", s3d.poly([(-PANEL_WIDTH / 2 - x_shift, -PANEL_HEIGHT / 2), (PANEL_WIDTH / 2 - x_shift, -PANEL_HEIGHT / 2), (PANEL_WIDTH / 2 - x_shift, PANEL_HEIGHT / 2 - TAB_HEIGHT), s3d.arc(center=(arc_cx - x_shift, arc_cy), r=arc_radius, start=arc_start, end=arc_end), (-PANEL_WIDTH / 2 - x_shift, PANEL_HEIGHT / 2)]), PANEL_THICKNESS)
s3d.chamfer(panel, CHAMFER_DISTANCE)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
s3d.hole(panel, MOUNT_HOLE_DIAMETER, on=[(-PANEL_WIDTH / 2 + MOUNT_OFFSET - x_shift, -PANEL_HEIGHT / 2 + MOUNT_OFFSET), (PANEL_WIDTH / 2 - MOUNT_OFFSET - x_shift, -PANEL_HEIGHT / 2 + MOUNT_OFFSET), (PANEL_WIDTH / 2 - MOUNT_OFFSET - x_shift, PANEL_HEIGHT / 2 - MOUNT_OFFSET), (-PANEL_WIDTH / 2 + MOUNT_OFFSET - x_shift, PANEL_HEIGHT / 2 - MOUNT_OFFSET)])
slot = s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, SLOT_HEIGHT, PANEL_THICKNESS + 2 * CHAMFER_DISTANCE), x=-PANEL_WIDTH / 2 + SLOT_WIDTH / 2 + 5 - x_shift, z=-CHAMFER_DISTANCE)
s3d.cut(panel, slot)
rib_count = int(PANEL_WIDTH / (RIB_WIDTH * 3))
rib_spacing = PANEL_WIDTH / (rib_count + 1)
ribs = [s3d.at(s3d.box("StiffeningRib", RIB_WIDTH, PANEL_HEIGHT - 20, RIB_HEIGHT), x=-PANEL_WIDTH / 2 + i * rib_spacing - x_shift, z=PANEL_THICKNESS) for i in range(1, rib_count + 1)]
s3d.join(panel, ribs)