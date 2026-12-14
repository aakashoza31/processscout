import sand3d as s3d
import math

BELLOWS_LENGTH = 80.0
BELLOWS_OUTER_DIA = 30.0
BELLOWS_INNER_DIA = 20.0
NUM_CORRUGATIONS = 6
CORRUGATION_HEIGHT = 2.0
BASE_FLANGE_LENGTH = 8.0
BASE_FLANGE_EXTRA = 5.0
CHAMFER_DIST = 2.0

outer_radius = BELLOWS_OUTER_DIA / 2
inner_radius = BELLOWS_INNER_DIA / 2
base_outer_radius = outer_radius + BASE_FLANGE_EXTRA
half_pitch = BELLOWS_LENGTH / (NUM_CORRUGATIONS * 2)
top_z = BASE_FLANGE_LENGTH + BELLOWS_LENGTH
last_peak_z = BASE_FLANGE_LENGTH + (NUM_CORRUGATIONS * 2 - 1) * half_pitch
slope_length = math.hypot(CORRUGATION_HEIGHT, top_z - last_peak_z)
profile = [(inner_radius, 0), (base_outer_radius, 0), (base_outer_radius, BASE_FLANGE_LENGTH), (outer_radius, BASE_FLANGE_LENGTH), (outer_radius + CORRUGATION_HEIGHT, BASE_FLANGE_LENGTH + half_pitch), (outer_radius, BASE_FLANGE_LENGTH + 2 * half_pitch), (outer_radius + CORRUGATION_HEIGHT, BASE_FLANGE_LENGTH + 3 * half_pitch), (outer_radius, BASE_FLANGE_LENGTH + 4 * half_pitch), (outer_radius + CORRUGATION_HEIGHT, BASE_FLANGE_LENGTH + 5 * half_pitch), (outer_radius, BASE_FLANGE_LENGTH + 6 * half_pitch), (outer_radius + CORRUGATION_HEIGHT, BASE_FLANGE_LENGTH + 7 * half_pitch), (outer_radius, BASE_FLANGE_LENGTH + 8 * half_pitch), (outer_radius + CORRUGATION_HEIGHT, BASE_FLANGE_LENGTH + 9 * half_pitch), (outer_radius, BASE_FLANGE_LENGTH + 10 * half_pitch), (outer_radius + CORRUGATION_HEIGHT, BASE_FLANGE_LENGTH + 11 * half_pitch)]
profile += [(outer_radius + CHAMFER_DIST * CORRUGATION_HEIGHT / slope_length, top_z - CHAMFER_DIST * (top_z - last_peak_z) / slope_length), (outer_radius - CHAMFER_DIST, top_z), (inner_radius + CHAMFER_DIST, top_z), (inner_radius, top_z - CHAMFER_DIST)]
bellows = s3d.revolve("Bellows", profile)