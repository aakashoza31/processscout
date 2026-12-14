import sand3d as s3d
import math
OUTER_RADIUS = 30
OUTER_HEIGHT = 30
SHELL_THICKNESS = 2
INNER_RADIUS = OUTER_RADIUS - SHELL_THICKNESS
GASKET_WIDTH = 4
GASKET_DEPTH = 1.5
VENT_SLOT_WIDTH = 4
VENT_SLOT_LENGTH = 20
VENT_SLOT_SPACING = 10
VENT_ROWS = 2
VENT_COLUMNS = 3
RIB_HEIGHT = 8
RIB_THICKNESS = 3
RIB_WIDTH = 16
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_OFFSET_X = 12
MOUNT_HOLE_OFFSET_Y = 10
CHAMFER_DIST = 0.5
CUTTER_EXTRA_DEPTH = SHELL_THICKNESS * 2

result = s3d.cylinder("Enclosure", OUTER_RADIUS * 2, OUTER_HEIGHT)
inner_cavity = s3d.at(s3d.cylinder("Inner cavity", INNER_RADIUS * 2, OUTER_HEIGHT - SHELL_THICKNESS * 2), z=SHELL_THICKNESS)
s3d.cut(result, inner_cavity)
s3d.chamfer(result, CHAMFER_DIST, edges="top", angle=30)
groove_radius = INNER_RADIUS - GASKET_WIDTH / 2
groove = s3d.at(s3d.cylinder("Gasket groove cutter", groove_radius * 2, GASKET_DEPTH), z=OUTER_HEIGHT - GASKET_DEPTH)
s3d.cut(result, groove)
rib_radius = INNER_RADIUS - RIB_THICKNESS
rib = s3d.at(s3d.cylinder("Internal rib", rib_radius * 2, RIB_HEIGHT), z=OUTER_HEIGHT - RIB_HEIGHT)
s3d.join(result, rib)
holes = s3d.at(s3d.cylinder("Mounting hole cutter", MOUNT_HOLE_DIAMETER, OUTER_HEIGHT + CUTTER_EXTRA_DEPTH), on=s3d.grid(2, 2, MOUNT_HOLE_OFFSET_X * 2, MOUNT_HOLE_OFFSET_Y * 2), z=-CUTTER_EXTRA_DEPTH / 2)
s3d.cut(result, holes)