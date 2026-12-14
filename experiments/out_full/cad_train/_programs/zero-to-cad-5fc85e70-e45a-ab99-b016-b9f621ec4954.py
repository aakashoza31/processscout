import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
RIM_HEIGHT = 5.0
RIM_THICKNESS = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER_DISTANCE = 0.5

OUTER_RADIUS = min(BASE_LENGTH, BASE_WIDTH) / 2 + RIM_THICKNESS / 2
INNER_RADIUS = OUTER_RADIUS - RIM_THICKNESS
DIAGONAL_FACTOR = math.sqrt(2) / 2
CLIP_DIAGONAL = CHAMFER_DISTANCE / math.sqrt(2)


def clipped_octagon(radius):
    diagonal = radius * DIAGONAL_FACTOR
    clip = CLIP_DIAGONAL
    distance = CHAMFER_DISTANCE
    return s3d.poly([
        (radius - distance, 0), (radius - clip, clip),
        (diagonal + clip, diagonal - clip), (diagonal - clip, diagonal - clip),
        (clip, radius - clip), (-clip, radius - clip),
        (-diagonal + clip, diagonal - clip), (-diagonal - clip, diagonal - clip),
        (-radius + distance, 0), (-radius + clip, -clip),
        (-diagonal - clip, -diagonal + clip), (-diagonal + clip, -diagonal + clip),
        (-clip, -radius + clip), (clip, -radius + clip),
        (diagonal - clip, -diagonal + clip), (diagonal + clip, -diagonal - clip)
    ])

base_profile = s3d.poly([(-BASE_LENGTH / 2 + CHAMFER_DISTANCE, -BASE_WIDTH / 2), (BASE_LENGTH / 2 - CHAMFER_DISTANCE, -BASE_WIDTH / 2), (BASE_LENGTH / 2, -BASE_WIDTH / 2 + CHAMFER_DISTANCE), (BASE_LENGTH / 2, BASE_WIDTH / 2 - CHAMFER_DISTANCE), (BASE_LENGTH / 2 - CHAMFER_DISTANCE, BASE_WIDTH / 2), (-BASE_LENGTH / 2 + CHAMFER_DISTANCE, BASE_WIDTH / 2), (-BASE_LENGTH / 2, BASE_WIDTH / 2 - CHAMFER_DISTANCE), (-BASE_LENGTH / 2, -BASE_WIDTH / 2 + CHAMFER_DISTANCE)])
base = s3d.extrude("base", base_profile, BASE_THICKNESS)
rim = s3d.at(s3d.extrude("rim", clipped_octagon(OUTER_RADIUS), RIM_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, rim)
inner_cutter = s3d.at(s3d.extrude("inner_cutter", clipped_octagon(INNER_RADIUS), RIM_HEIGHT + BASE_THICKNESS + RIM_HEIGHT + CHAMFER_DISTANCE), z=BASE_THICKNESS)
s3d.cut(base, inner_cutter)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y))