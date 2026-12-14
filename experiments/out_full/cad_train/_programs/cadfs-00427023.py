import sand3d as s3d

PLATE_WIDTH = 71.31
PLATE_Y_MIN = -0.639
PLATE_Y_MAX = 38.09
PLATE_HEIGHT = 5.0
ELLIPSE_MAJOR_RADIUS = 4.0
ELLIPSE_MINOR_RADIUS = 1.0
RAISED_HEIGHT = 0.5
PLATE_DEPTH = PLATE_Y_MAX - PLATE_Y_MIN
PLATE_Y_CENTER = (PLATE_Y_MIN + PLATE_Y_MAX) / 2
PLATE_TOP = PLATE_HEIGHT

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_HEIGHT)

def raised_pad(x, y, axis, major_radius=ELLIPSE_MAJOR_RADIUS):
    profile = s3d.ellipse(2 * major_radius, 2 * ELLIPSE_MINOR_RADIUS) if axis == "x" else s3d.ellipse(2 * ELLIPSE_MINOR_RADIUS, 2 * major_radius)
    return s3d.at(s3d.extrude("Raised ellipse", profile, RAISED_HEIGHT), x=x - PLATE_WIDTH / 2, y=y - PLATE_Y_CENTER, z=PLATE_TOP)

# Source-defined pad centers (millimetres, rounded to 0.01); four centers per row at 2.5 mm pitch.
raised = []
for axis, fixed, coords in [
    ("y", 4.66, [3.85, 6.35, 8.85, 11.35]),
    ("x", 7.57, [10.32, 12.82, 15.32, 17.82]),
    ("y", 23.70, [3.85, 6.35, 8.85, 11.35]),
    ("x", 17.39, [0.99, 3.49, 5.99, 8.49]),
    ("y", 4.99, [24.35, 26.85, 29.35, 31.85]),
    ("y", 14.26, [13.78, 16.28, 18.78, 21.28]),
    ("x", 17.24, [19.95, 22.45, 24.95, 27.45]),
    ("x", 27.81, [10.46, 12.96, 15.46, 17.96]),
    ("y", 23.61, [23.92, 26.42, 28.92, 31.42]),
    ("x", 38.34, [1.00, 3.50, 6.00, 8.50]),
    ("y", 14.05, [34.54, 37.04, 39.54, 42.04]),
    ("x", 38.02, [19.87, 22.37, 24.87, 27.37]),
]:
    for index, varying in enumerate(coords):
        x, y = (varying, fixed) if axis == "y" else (fixed, varying)
        radius = 4.13 if axis == "x" and index == 1 and fixed == 7.57 else ELLIPSE_MAJOR_RADIUS
        raised.append(raised_pad(x, y, axis, radius))
s3d.join(plate, raised)