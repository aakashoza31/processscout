import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 10.0
RIB_PROTRUSION = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
BLIND_HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = THICKNESS * 0.8

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
rib_outer_radius = outer_radius + RIB_PROTRUSION
blind_hole_radius = BLIND_HOLE_DIAMETER / 2
blind_hole_bottom = THICKNESS - BLIND_HOLE_DEPTH
fillet_center_radius = rib_outer_radius - FILLET_RADIUS

profile = s3d.poly([
    s3d.arc(center=(fillet_center_radius, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (rib_outer_radius, THICKNESS - CHAMFER_DISTANCE),
    (rib_outer_radius - CHAMFER_DISTANCE, THICKNESS),
    (blind_hole_radius + CHAMFER_DISTANCE, THICKNESS),
    (blind_hole_radius, THICKNESS - CHAMFER_DISTANCE),
    (blind_hole_radius, blind_hole_bottom),
    (0, blind_hole_bottom),
    (0, 0),
    (fillet_center_radius, 0),
])
disk = s3d.revolve("parametric_disk", profile)