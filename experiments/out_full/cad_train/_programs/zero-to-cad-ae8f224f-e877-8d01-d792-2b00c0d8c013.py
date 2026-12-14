import sand3d as s3d
import math
OUTER_RADIUS = 30
CAP_HEIGHT = 20
WALL_THICKNESS = 5
APERTURE_DIAMETER = 5
INNER_FILLET_RADIUS = 2
OUTER_CHAMFER_DISTANCE = 0.6
TAB_WIDTH = 12
TAB_HEIGHT = 8
TAB_THICKNESS = 4
RIB_RADIUS = 8
RIB_THICKNESS = 3
VENT_SLOT_WIDTH = 2
VENT_SLOT_LENGTH = 15
VENT_SLOT_DEPTH = 2
VENT_SLOT_RADIUS = OUTER_RADIUS - WALL_THICKNESS - 2
VENT_SLOT_COUNT = 12
VENT_SLOT_ANGLE = 360 / VENT_SLOT_COUNT
CUTTER_EXTRA_DEPTH = WALL_THICKNESS
body = s3d.cylinder("cap", 2 * OUTER_RADIUS, CAP_HEIGHT)
cavity_height = CAP_HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), cavity_height), z=WALL_THICKNESS)
body = s3d.cut(body, cavity)
s3d.hole(body, APERTURE_DIAMETER, on=(0, 0), depth=WALL_THICKNESS)
rib = s3d.at(s3d.cylinder("inner rib", 2 * RIB_RADIUS, RIB_THICKNESS), z=WALL_THICKNESS)
body = s3d.join(body, rib)
tab = s3d.at(s3d.box("mounting tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), z=CAP_HEIGHT)
body = s3d.join(body, tab)
s3d.fillet(body, INNER_FILLET_RADIUS, edges="side")
s3d.chamfer(body, OUTER_CHAMFER_DISTANCE, edges="top", angle=30)