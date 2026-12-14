import sand3d as s3d

BASE_RADIUS = 30.0
OUTER_RADIUS = 45.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 5.0
PIN_HOLE_DIAMETER = 6.0
PIN_CBORE_DIAMETER = 10.0
PIN_CBORE_DEPTH = 4.0
CHAMFER = 1.0
FILLET_RADIUS = 2.0

top_height = BASE_THICKNESS + RIB_HEIGHT
rib_inner_radius = OUTER_RADIUS - RIB_WIDTH
pin_hole_radius = PIN_HOLE_DIAMETER / 2
pin_cbore_radius = PIN_CBORE_DIAMETER / 2
counterbore_bottom = top_height - PIN_CBORE_DEPTH
fillet_center_radius = OUTER_RADIUS - FILLET_RADIUS
fillet_center_height = top_height - FILLET_RADIUS
profile = s3d.poly([
    (pin_hole_radius, 0),
    (pin_hole_radius, counterbore_bottom),
    (pin_cbore_radius, counterbore_bottom),
    (pin_cbore_radius, top_height - CHAMFER),
    (pin_cbore_radius + CHAMFER, top_height),
    (rib_inner_radius, top_height),
    s3d.arc(center=(fillet_center_radius, fillet_center_height), r=FILLET_RADIUS, start=90, end=0),
    (OUTER_RADIUS, CHAMFER),
    (OUTER_RADIUS - CHAMFER, 0),
    (pin_hole_radius, 0),
])
part = s3d.revolve("ParametricRevolvedPart", profile)
part = s3d.transform(part, rx=90)