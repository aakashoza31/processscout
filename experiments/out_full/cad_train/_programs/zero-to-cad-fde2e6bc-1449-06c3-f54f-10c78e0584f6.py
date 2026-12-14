import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 10.0
CENTRAL_HOLE_DIAMETER = 10.0
RIM_CHAMFER = 1.5

outer_radius = OUTER_DIAMETER / 2
hole_radius = CENTRAL_HOLE_DIAMETER / 2
outer_flat_radius = outer_radius - RIM_CHAMFER
hole_flat_radius = hole_radius + RIM_CHAMFER
bottom_chamfer_height = RIM_CHAMFER
top_chamfer_height = PLATE_THICKNESS - RIM_CHAMFER

plate = s3d.revolve("ChamferedPlate", [
    (hole_flat_radius, 0),
    (outer_flat_radius, 0),
    (outer_radius, bottom_chamfer_height),
    (outer_radius, top_chamfer_height),
    (outer_flat_radius, PLATE_THICKNESS),
    (hole_flat_radius, PLATE_THICKNESS),
    (hole_radius, top_chamfer_height),
    (hole_radius, bottom_chamfer_height),
])