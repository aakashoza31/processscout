import sand3d as s3d

SIDE = 76.2
BASE_THICKNESS = 3.0
WALL_THICKNESS = 3.0
WALL_HEIGHT = 38.1
PLATFORM_RADIUS = 12.7
PLATFORM_HEIGHT = 12.7
PIN_RADIUS = 3.175
PIN_HEIGHT = 25.4
OVERLAP = 0.1

HALF_SIDE = SIDE / 2
WALL_BOTTOM = BASE_THICKNESS - OVERLAP
WALL_DEPTH = WALL_HEIGHT + OVERLAP
WALL_CENTER_Z = WALL_BOTTOM + WALL_DEPTH / 2

part = s3d.box("Part", SIDE, SIDE, BASE_THICKNESS)

def wall(w, d, x, y):
    return s3d.at(s3d.box("Wall", w, d, WALL_DEPTH), x=x, y=y, z=WALL_BOTTOM)

walls = [
    wall(WALL_THICKNESS, SIDE, -HALF_SIDE + WALL_THICKNESS / 2, 0),
    wall(WALL_THICKNESS, SIDE, HALF_SIDE - WALL_THICKNESS / 2, 0),
    wall(SIDE, WALL_THICKNESS, 0, -HALF_SIDE + WALL_THICKNESS / 2),
    wall(SIDE, WALL_THICKNESS, 0, HALF_SIDE - WALL_THICKNESS / 2),
]
s3d.join(part, walls)

platform = s3d.at(
    s3d.cylinder("Circular platform", PLATFORM_RADIUS * 2, PLATFORM_HEIGHT + OVERLAP),
    z=BASE_THICKNESS - OVERLAP,
)
s3d.join(part, platform)

pin = s3d.at(
    s3d.cylinder("Central pin", PIN_RADIUS * 2, PIN_HEIGHT + OVERLAP),
    z=BASE_THICKNESS + PLATFORM_HEIGHT - OVERLAP,
)
s3d.join(part, pin)