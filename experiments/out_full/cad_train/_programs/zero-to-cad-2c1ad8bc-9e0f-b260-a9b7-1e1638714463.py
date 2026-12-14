import sand3d as s3d
import math
OUTER_WIDTH_BASE = 80.0
OUTER_DEPTH_BASE = 70.0
OUTER_HEIGHT = 100.0
TOP_WIDTH_FACTOR = 0.6
TOP_DEPTH_FACTOR = 0.5
WALL_THICKNESS = 3.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_HEIGHT = 20.0
VENT_SLOT_SPACING = 25.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.8
top_width = OUTER_WIDTH_BASE * TOP_WIDTH_FACTOR
top_depth = OUTER_DEPTH_BASE * TOP_DEPTH_FACTOR
inner_width = OUTER_WIDTH_BASE - 2 * WALL_THICKNESS
inner_depth = OUTER_DEPTH_BASE - 2 * WALL_THICKNESS
inner_top_width = top_width - 2 * WALL_THICKNESS
inner_top_depth = top_depth - 2 * WALL_THICKNESS
outer = s3d.extrude("Enclosure", s3d.rect(OUTER_WIDTH_BASE, OUTER_DEPTH_BASE), OUTER_HEIGHT + CHAMFER_DISTANCE, taper=math.degrees(math.atan((OUTER_WIDTH_BASE - top_width) / (2 * (OUTER_HEIGHT + CHAMFER_DISTANCE)))))
inner = s3d.extrude("Cavity", s3d.rect(inner_width, inner_depth), OUTER_HEIGHT - WALL_THICKNESS + WALL_THICKNESS, taper=math.degrees(math.atan((inner_width - inner_top_width) / (2 * (OUTER_HEIGHT - WALL_THICKNESS + WALL_THICKNESS)))))
s3d.at(inner, z=-WALL_THICKNESS)
s3d.cut(outer, inner)
slot = s3d.at(s3d.box("Vent", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, OUTER_HEIGHT + 3 * VENT_SLOT_SPACING), y=OUTER_DEPTH_BASE / 2, z=0)
s3d.cut(outer, slot)