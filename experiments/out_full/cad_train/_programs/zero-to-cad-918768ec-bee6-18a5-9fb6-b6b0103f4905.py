import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
HOLE_DIAMETER = 12.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_MARGIN = 2.0
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 1.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = HOLE_DIAMETER / 2
profile = s3d.poly([
    s3d.arc(center=(inner_radius + FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=-180),
    (inner_radius, BASE_THICKNESS),
    (outer_radius - RIB_MARGIN - RIB_WIDTH, BASE_THICKNESS),
    (outer_radius - RIB_MARGIN - RIB_WIDTH, BASE_THICKNESS + RIB_HEIGHT - CHAMFER_DISTANCE),
    (outer_radius - RIB_MARGIN - RIB_WIDTH + CHAMFER_DISTANCE, BASE_THICKNESS + RIB_HEIGHT),
    (outer_radius - RIB_MARGIN - CHAMFER_DISTANCE, BASE_THICKNESS + RIB_HEIGHT),
    (outer_radius - RIB_MARGIN, BASE_THICKNESS + RIB_HEIGHT - CHAMFER_DISTANCE),
    (outer_radius - RIB_MARGIN, BASE_THICKNESS),
    (outer_radius, BASE_THICKNESS),
    s3d.arc(center=(outer_radius - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=-90),
    (inner_radius + FILLET_RADIUS, 0)
])
plate = s3d.revolve("plate", profile)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=BASE_THICKNESS / 2 + 0.5, on=plate.face("top"))