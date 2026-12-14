import sand3d as s3d

PLATE_DEPTH = 10.0
TOP_RADIUS = 10.0
BOTTOM_RADIUS = 20.0
BOTTOM_CENTER_Y = -15.0
HOLE_CENTER_Y = -15.0
SIDE_HOLE_OFFSET = 12.5
SMALL_HOLE_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 5.0
CENTER_HOLE_DIAMETER = 9.0
TOP_HOLE_DIAMETER = 6.0

outline = s3d.poly([
    s3d.arc(center=(0, BOTTOM_CENTER_Y), r=BOTTOM_RADIUS, start=180, end=360),
    (TOP_RADIUS, 25.0),
    s3d.arc(center=(0, 25.0), r=TOP_RADIUS, start=0, end=180),
    (-BOTTOM_RADIUS, BOTTOM_CENTER_Y),
])
plate = s3d.extrude("Plate", outline, PLATE_DEPTH)
s3d.hole(plate, TOP_HOLE_DIAMETER, on=(0, 25.0))
s3d.hole(plate, CENTER_HOLE_DIAMETER, on=(0, HOLE_CENTER_Y))
small_holes = [(0, -5.5), (-SIDE_HOLE_OFFSET, -15.0), (0, -24.5), (SIDE_HOLE_OFFSET, -15.0)]
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=small_holes, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))