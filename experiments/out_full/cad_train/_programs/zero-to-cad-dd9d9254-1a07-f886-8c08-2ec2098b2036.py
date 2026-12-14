import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 10.0
RECESS_DIAMETER = 30.0
RECESS_DEPTH = 4.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIAMETER / 2.0
inner_radius = INNER_DIAMETER / 2.0
rib_outer_radius = outer_radius + RIB_WIDTH
hole_pattern_radius = (inner_radius + outer_radius) / 2.0

plate = s3d.tube("Part", OUTER_DIAMETER, INNER_DIAMETER, THICKNESS)
rib = s3d.tube("Rib", rib_outer_radius * 2, OUTER_DIAMETER, RIB_HEIGHT)
rib = s3d.at(rib, z=0)
plate = s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, hole_pattern_radius))
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)