import sand3d as s3d
import math

KNOB_HEIGHT = 25
BASE_RADIUS = 15
TOP_RADIUS = 12
RIB_EXTENSION = 3
RIB_HEIGHT = 5
RIB_THICKNESS = 3
RIB_COUNT = 6
HOLE_DIAMETER = 8
CHAMFER_SIZE = 0.5

slope_length = math.sqrt((BASE_RADIUS - TOP_RADIUS) ** 2 + RIB_HEIGHT ** 2)
top_chamfer_run = CHAMFER_SIZE * (BASE_RADIUS - TOP_RADIUS) / slope_length
top_chamfer_drop = CHAMFER_SIZE * RIB_HEIGHT / slope_length
knob = s3d.revolve("Knob", [
    (HOLE_DIAMETER / 2, 0),
    (BASE_RADIUS, 0),
    (BASE_RADIUS, KNOB_HEIGHT - RIB_HEIGHT),
    (TOP_RADIUS + top_chamfer_run, KNOB_HEIGHT - top_chamfer_drop),
    (TOP_RADIUS + top_chamfer_run - CHAMFER_SIZE, KNOB_HEIGHT),
    (HOLE_DIAMETER / 2 + CHAMFER_SIZE, KNOB_HEIGHT),
    (HOLE_DIAMETER / 2, KNOB_HEIGHT - CHAMFER_SIZE),
])