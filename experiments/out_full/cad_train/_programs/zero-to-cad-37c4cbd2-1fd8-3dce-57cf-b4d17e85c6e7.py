import sand3d as s3d
HOLE_DIAMETER = 20.0
WALL_THICKNESS = 5.0
AMPLITUDE = 8.0
CONVOLUTIONS = 6
TOTAL_LENGTH = 80.0

hole_radius = HOLE_DIAMETER / 2
base_radius = hole_radius + WALL_THICKNESS
outer_max_radius = base_radius + AMPLITUDE
segment_height = TOTAL_LENGTH / (CONVOLUTIONS * 2)

profile = [(base_radius, 0), (outer_max_radius, segment_height), (base_radius, 2 * segment_height), (outer_max_radius, 3 * segment_height), (base_radius, 4 * segment_height), (outer_max_radius, 5 * segment_height), (base_radius, 6 * segment_height), (outer_max_radius, 7 * segment_height), (base_radius, 8 * segment_height), (outer_max_radius, 9 * segment_height), (base_radius, 10 * segment_height), (outer_max_radius, 11 * segment_height), (base_radius, TOTAL_LENGTH), (hole_radius, TOTAL_LENGTH), (hole_radius, 0)]
bellows = s3d.transform(s3d.revolve("Bellows", profile), rx=-90)