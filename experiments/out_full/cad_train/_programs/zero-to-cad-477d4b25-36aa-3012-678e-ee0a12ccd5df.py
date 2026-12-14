import sand3d as s3d

OUTER_DIAMETER = 80.0
FLANGE_HEIGHT = 10.0
SHELL_THICKNESS = 2.0
INNER_HOLE_DIAMETER = 20.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 8.0
RIB_CLEARANCE = 2.0
RIB_SPACING_DEG = 30.0
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - SHELL_THICKNESS
rib_inner_radius = INNER_HOLE_DIAMETER / 2 + RIB_CLEARANCE
rib_radial_depth = inner_radius - rib_inner_radius
flange = s3d.extrude("flange", s3d.circle(OUTER_DIAMETER), FLANGE_HEIGHT)
s3d.hole(flange, 2 * inner_radius)
rib_profile = s3d.poly([
    (CHAMFER_DISTANCE, -RIB_WIDTH / 2),
    (rib_radial_depth - CHAMFER_DISTANCE, -RIB_WIDTH / 2),
    (rib_radial_depth, -RIB_WIDTH / 2 + CHAMFER_DISTANCE),
    (rib_radial_depth, RIB_WIDTH / 2 - CHAMFER_DISTANCE),
    (rib_radial_depth - CHAMFER_DISTANCE, RIB_WIDTH / 2),
    (CHAMFER_DISTANCE, RIB_WIDTH / 2),
    (0, RIB_WIDTH / 2 - CHAMFER_DISTANCE),
    (0, -RIB_WIDTH / 2 + CHAMFER_DISTANCE),
])
rib = s3d.extrude("rib", rib_profile, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(12, rib_inner_radius))
s3d.join(flange, ribs)