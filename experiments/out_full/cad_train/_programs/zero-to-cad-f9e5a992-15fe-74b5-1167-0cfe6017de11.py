import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
BASE_THICKNESS = 5.0
DOME_HEIGHT = 20.0
DOME_STEPS = 4
CHAMFER_SIZE = 0.8
VENT_WIDTH = 30.0
VENT_HEIGHT = 10.0
VENT_DEPTH = 25.0

base = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
radius_start = max(COVER_LENGTH, COVER_WIDTH) / 2 - CHAMFER_SIZE
dome = s3d.revolve("Dome", [(0, 0), (radius_start, 0), (radius_start * 0.75, DOME_HEIGHT / 4), (radius_start * 0.5, DOME_HEIGHT / 2), (radius_start * 0.25, 3 * DOME_HEIGHT / 4), (CHAMFER_SIZE * 0.2, DOME_HEIGHT), (0, DOME_HEIGHT)])
s3d.at(dome, z=BASE_THICKNESS)
s3d.join(base, dome)
vent = s3d.at(s3d.box("Vent cutter", VENT_WIDTH, VENT_DEPTH, VENT_HEIGHT), y=COVER_WIDTH / 2 - VENT_DEPTH / 2, z=BASE_THICKNESS + (BASE_THICKNESS + DOME_HEIGHT / 2 - (BASE_THICKNESS + DOME_HEIGHT) / 2) - VENT_HEIGHT / 2)
s3d.cut(base, vent)