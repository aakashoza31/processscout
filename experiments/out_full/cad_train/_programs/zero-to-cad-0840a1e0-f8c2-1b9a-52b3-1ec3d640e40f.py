import sand3d as s3d
import math

OUTER_RADIUS = 30.0
WALL_THICKNESS = 4.0
CLIP_HEIGHT = 60.0
CLASP_HEIGHT = 12.0
CLASP_EXTENSION = 8.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
GROOVE_START = 20.0
CHAMFER_SIZE = 1.0

inner_radius = OUTER_RADIUS - WALL_THICKNESS
clasp_base_height = CLIP_HEIGHT - CLASP_HEIGHT
clasp_peak_height = CLIP_HEIGHT - CLASP_HEIGHT / 2
clasp_slope_width = CLASP_EXTENSION
clasp_slope_height = CLASP_HEIGHT / 2
clasp_slope_length = math.sqrt(clasp_slope_width * clasp_slope_width + clasp_slope_height * clasp_slope_height)
outer_chamfer_radius = OUTER_RADIUS + clasp_slope_width * CHAMFER_SIZE / clasp_slope_length
outer_chamfer_height = CLIP_HEIGHT - clasp_slope_height * CHAMFER_SIZE / clasp_slope_length
groove_top = GROOVE_START + GROOVE_DEPTH
profile = [
    (inner_radius, 0),
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS, clasp_base_height),
    (OUTER_RADIUS + CLASP_EXTENSION, clasp_peak_height),
    (outer_chamfer_radius, outer_chamfer_height),
    (outer_chamfer_radius, CLIP_HEIGHT),
    (inner_radius + CHAMFER_SIZE, CLIP_HEIGHT),
    (inner_radius, CLIP_HEIGHT - CHAMFER_SIZE),
    (inner_radius, groove_top),
    (inner_radius - GROOVE_WIDTH, groove_top),
    (inner_radius - GROOVE_WIDTH, GROOVE_START),
    (inner_radius, GROOVE_START),
]
clip = s3d.revolve("ClipBody", profile)