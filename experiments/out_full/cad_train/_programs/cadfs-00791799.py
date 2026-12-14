import sand3d as s3d

HALF_STRAIGHT_X = 25.4
HALF_STRAIGHT_Y = 19.05
LOBE_CENTER_X = 38.1
LOBE_CENTER_Y = 19.05
LOBE_RADIUS = 12.7
HOLE_RADIUS = 12.7
THICKNESS = 12.7
EXTRUDE_OFFSET = 25.4

profile = s3d.poly([
    (HALF_STRAIGHT_X, HALF_STRAIGHT_Y),
    (-HALF_STRAIGHT_X, HALF_STRAIGHT_Y),
    s3d.arc(center=(-LOBE_CENTER_X, LOBE_CENTER_Y), r=LOBE_RADIUS, start=0, end=270),
    (-LOBE_CENTER_X, -LOBE_CENTER_Y + 12.7),
    s3d.arc(center=(-LOBE_CENTER_X, -LOBE_CENTER_Y), r=LOBE_RADIUS, start=90, end=360),
    (-HALF_STRAIGHT_X, -HALF_STRAIGHT_Y),
    (HALF_STRAIGHT_X, -HALF_STRAIGHT_Y),
    s3d.arc(center=(LOBE_CENTER_X, -LOBE_CENTER_Y), r=LOBE_RADIUS, start=180, end=450),
    (LOBE_CENTER_X, LOBE_CENTER_Y - 12.7),
    s3d.arc(center=(LOBE_CENTER_X, LOBE_CENTER_Y), r=LOBE_RADIUS, start=270, end=540),
])
plate = s3d.extrude("Plate", profile, THICKNESS)
plate = s3d.at(plate, z=EXTRUDE_OFFSET)
s3d.hole(plate, 2 * HOLE_RADIUS)