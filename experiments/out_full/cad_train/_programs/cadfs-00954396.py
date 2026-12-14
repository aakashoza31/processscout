import sand3d as s3d

PLATE_WIDTH = 44.4
PLATE_HEIGHT = 99.9
PLATE_THICKNESS = 4.0

# Opening bounds (left, right, top, bottom) in millimetres, rounded to 0.01.
OPENINGS = [
    (-17.35, -5.74, 40.30, 27.64),
    (-17.35, -5.47, 21.83, 8.11),
    (4.55, 16.95, 40.56, 28.16),
    (4.29, 16.95, 21.57, 8.11),
]

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)

def opening(bounds):
    left, right, top, bottom = bounds
    width = right - left
    height = top - bottom
    center_x = (left + right) / 2
    center_y = (top + bottom) / 2 + 0.5
    s3d.pocket(plate, s3d.rect(width, height), depth=PLATE_THICKNESS, on=plate.face("top").move(x=center_x, y=center_y))

for bounds in OPENINGS:
    opening(bounds)