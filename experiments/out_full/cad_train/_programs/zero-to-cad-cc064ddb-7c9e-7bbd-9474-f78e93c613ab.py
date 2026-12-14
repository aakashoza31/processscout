import sand3d as s3d
import math

BASE_HEIGHT = 30.0
BASE_DIA = 25.0
CROWN_HEIGHT = 12.0
CROWN_DIA = 40.0
BORE_DIA = 6.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 2.0
VENT_RADIUS = 3.0
FILLET_RADIUS = 2.0

base_radius = BASE_DIA / 2
crown_radius = CROWN_DIA / 2
total_height = BASE_HEIGHT + CROWN_HEIGHT
vent_path_radius = crown_radius - VENT_RADIUS - 1.0

knob = s3d.cylinder("knob", BASE_DIA, BASE_HEIGHT)
crown = s3d.at(s3d.cylinder("crown", CROWN_DIA, CROWN_HEIGHT), z=BASE_HEIGHT)
s3d.join(knob, crown)
s3d.hole(knob, BORE_DIA)
s3d.chamfer(knob, FILLET_RADIUS, edges="all", angle=20.0)