import sand3d as s3d

OVERALL_LENGTH = 80.0
NUM_CORRUGATIONS = 6
INNER_CORE_RADIUS = 15.0
WALL_THICKNESS = 1.0
GAP_BETWEEN_WALLS = 0.5
FILLET_RADIUS = 2.0

inner_wall_inner_radius = INNER_CORE_RADIUS
inner_wall_outer_radius = inner_wall_inner_radius + WALL_THICKNESS
outer_wall_inner_radius = inner_wall_outer_radius + GAP_BETWEEN_WALLS
outer_wall_outer_radius = outer_wall_inner_radius + WALL_THICKNESS
segment_length = OVERALL_LENGTH / NUM_CORRUGATIONS

profile = [(0, 0), (outer_wall_inner_radius, 0)]
profile += [(outer_wall_outer_radius, segment_length / 2), (outer_wall_inner_radius, segment_length)]
profile += [(outer_wall_outer_radius, segment_length * 1.5), (outer_wall_inner_radius, segment_length * 2)]
profile += [(outer_wall_outer_radius, segment_length * 2.5), (outer_wall_inner_radius, segment_length * 3)]
profile += [(outer_wall_outer_radius, segment_length * 3.5), (outer_wall_inner_radius, segment_length * 4)]
profile += [(outer_wall_outer_radius, segment_length * 4.5), (outer_wall_inner_radius, segment_length * 5)]
profile += [(outer_wall_outer_radius, segment_length * 5.5), (outer_wall_inner_radius, OVERALL_LENGTH)]
profile += [(0, OVERALL_LENGTH)]
bellows = s3d.revolve("bellows", profile)
