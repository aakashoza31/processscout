import sand3d as s3d

BASE_LEFT = -38.21
BASE_RIGHT = 42.14
BASE_BOTTOM = -41.22
BASE_TOP = 36.6
PLATE_DEPTH = 12.7
RAIL_DEPTH = 76.2

# RAIL_FOOTPRINTS are the four rail sketch bounds in mm, ordered left/right/bottom/top.
RAIL_FOOTPRINTS = [
    (-35.33, -25.40, 23.21, 32.21),
    (23.55, 33.71, 21.82, 30.83),
    (-33.71, -26.55, -36.37, -27.82),
    (22.63, 30.71, -36.14, -26.44),
]

CENTER_X = (BASE_LEFT + BASE_RIGHT) / 2
CENTER_Y = (BASE_BOTTOM + BASE_TOP) / 2
plate = s3d.box("plate", BASE_RIGHT - BASE_LEFT, BASE_TOP - BASE_BOTTOM, PLATE_DEPTH)

def rail(bounds):
    left, right, bottom, top = bounds
    piece = s3d.box("rail", right - left, top - bottom, RAIL_DEPTH)
    return s3d.at(piece, x=(left + right) / 2 - CENTER_X, y=(bottom + top) / 2 - CENTER_Y)

rails = [rail(bounds) for bounds in RAIL_FOOTPRINTS]
s3d.join(plate, rails)
