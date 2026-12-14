import sand3d as s3d
import math

HUB_DIAMETER = 30.0
HUB_HEIGHT = 10.0
FRUSTUM_BOTTOM_DIA = 80.0
FRUSTUM_TOP_DIA = 50.0
GEAR_THICKNESS = 15.0
NUM_TEETH = 12
TOOTH_DEPTH = 5.0
FILAMENT_COUNT = 6
FILAMENT_RADIUS = 2.0
FILAMENT_LENGTH = 20.0
CHAMFER_DIST = 0.5

hub_radius = HUB_DIAMETER / 2
hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT)
s3d.chamfer(hub, CHAMFER_DIST)
filaments = s3d.at(s3d.cylinder("filament", FILAMENT_RADIUS * 2, FILAMENT_LENGTH), on=s3d.ring(FILAMENT_COUNT, hub_radius - FILAMENT_RADIUS))
frustum = s3d.at(s3d.cone("frustum", FRUSTUM_BOTTOM_DIA, GEAR_THICKNESS, d2=FRUSTUM_TOP_DIA), z=HUB_HEIGHT + GEAR_THICKNESS - HUB_HEIGHT)
s3d.join(frustum, hub, filaments)