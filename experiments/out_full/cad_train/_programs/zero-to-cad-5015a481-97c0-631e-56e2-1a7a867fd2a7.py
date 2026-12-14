import sand3d as s3d
import math

OUTER_DIAMETER = 30.0
INNER_DIAMETER = 10.0
SPACER_HEIGHT = 20.0
SHOULDER_HEIGHT = 8.0
SHOULDER_ANGLE = 30.0
THREAD_INSERT_DIAMETER = 6.0
THREAD_INSERT_DEPTH = 5.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 12.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
shoulder_offset_radius = outer_radius - SHOULDER_HEIGHT * math.tan(math.radians(SHOULDER_ANGLE))
top_height = SPACER_HEIGHT + SHOULDER_HEIGHT

spacer = s3d.revolve("spacer", [
    (outer_radius, 0),
    (outer_radius, SPACER_HEIGHT),
    (shoulder_offset_radius, top_height - CHAMFER_DISTANCE),
    (shoulder_offset_radius - CHAMFER_DISTANCE, top_height),
    (inner_radius + CHAMFER_DISTANCE, top_height),
    (inner_radius, top_height - CHAMFER_DISTANCE),
    (inner_radius, 0),
])
rib = s3d.at(s3d.box("top_rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=top_height)
s3d.join(spacer, rib)