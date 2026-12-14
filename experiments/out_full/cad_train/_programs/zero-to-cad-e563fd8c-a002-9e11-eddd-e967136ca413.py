import sand3d as s3d
OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 10.0
BLIND_HOLE_DIAMETER = 30.0
BLIND_HOLE_DEPTH = 7.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
CHAMFER_SIZE = 2.0
plate = s3d.cylinder("parametric_part", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH)
rib_outer_radius = BLIND_HOLE_DIAMETER / 2 + RIB_WIDTH
rib_inner_radius = BLIND_HOLE_DIAMETER / 2
rib = s3d.tube("rib", rib_outer_radius * 2, rib_inner_radius * 2, RIB_HEIGHT)
s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(plate, rib)