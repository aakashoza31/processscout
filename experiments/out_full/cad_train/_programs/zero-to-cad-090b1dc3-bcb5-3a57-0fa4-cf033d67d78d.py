import sand3d as s3d

MAX_LENGTH = 100.0
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 4.0
CORRUGATION_AMPLITUDE = 5.0
CORRUGATION_PITCH = 12.0
NUM_CORRUGATIONS = 6
FLANGE_THICKNESS = 8.0
FLANGE_DIAMETER = 70.0
MOUNTING_HOLE_DIAMETER = 6.0
MOUNTING_HOLE_COUNT = 4
HOLE_PATTERN_RADIUS = (FLANGE_DIAMETER / 2.0) - 10.0
CHAMFER_SIZE = 2.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
flange_radius = FLANGE_DIAMETER / 2
total_length = FLANGE_THICKNESS + NUM_CORRUGATIONS * CORRUGATION_PITCH
flange_top_radius = flange_radius - CHAMFER_SIZE
body = s3d.revolve("Bellows", [(flange_top_radius, total_length), (flange_radius, total_length - CHAMFER_SIZE), (flange_radius, total_length - FLANGE_THICKNESS), (outer_radius + CORRUGATION_AMPLITUDE, 66), (outer_radius, 60), (outer_radius + CORRUGATION_AMPLITUDE, 54), (outer_radius, 48), (outer_radius + CORRUGATION_AMPLITUDE, 42), (outer_radius, 36), (outer_radius + CORRUGATION_AMPLITUDE, 30), (outer_radius, 24), (outer_radius + CORRUGATION_AMPLITUDE, 18), (outer_radius, 12), (outer_radius + CORRUGATION_AMPLITUDE, 6), (outer_radius, 0), (0, 0), (0, WALL_THICKNESS), (inner_radius, WALL_THICKNESS), (outer_radius + CORRUGATION_AMPLITUDE - WALL_THICKNESS, 6), (inner_radius, 12), (outer_radius + CORRUGATION_AMPLITUDE - WALL_THICKNESS, 18), (inner_radius, 24), (outer_radius + CORRUGATION_AMPLITUDE - WALL_THICKNESS, 30), (inner_radius, 36), (outer_radius + CORRUGATION_AMPLITUDE - WALL_THICKNESS, 42), (inner_radius, 48), (outer_radius + CORRUGATION_AMPLITUDE - WALL_THICKNESS, 54), (inner_radius, 60), (outer_radius + CORRUGATION_AMPLITUDE - WALL_THICKNESS, 66), (flange_radius - WALL_THICKNESS, 72), (flange_radius - WALL_THICKNESS, 76), (0, 76)])
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, FLANGE_THICKNESS + WALL_THICKNESS), x=flange_radius - RIB_THICKNESS / 2, z=total_length - WALL_THICKNESS)
s3d.join(body, rib)
s3d.hole(body, MOUNTING_HOLE_DIAMETER, on=s3d.ring(MOUNTING_HOLE_COUNT, HOLE_PATTERN_RADIUS).move(z=total_length / 2))