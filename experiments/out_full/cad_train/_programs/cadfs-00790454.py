import sand3d as s3d
PLATE_THICKNESS = 10.0
CENTER_HOLE_RADIUS = 11.0
LOBE_RADIUS = 8.73
LOBE_CENTER_DISTANCE = 53.35
INNER_X = 13.62
INNER_Y = 19.01
FILLET_MID_X = 15.41
FILLET_RADIUS = 19.01 - 13.62
SMALL_HOLE_RADIUS = 1.15

outline = s3d.poly([
    (LOBE_RADIUS, LOBE_CENTER_DISTANCE),
    s3d.arc(center=(0, LOBE_CENTER_DISTANCE), r=LOBE_RADIUS, start=0, end=180),
    (-INNER_X, INNER_Y),
    s3d.arc(center=(-FILLET_MID_X, FILLET_MID_X), r=FILLET_RADIUS, start=0, end=-90),
    (-LOBE_CENTER_DISTANCE, LOBE_RADIUS),
    s3d.arc(center=(-LOBE_CENTER_DISTANCE, 0), r=LOBE_RADIUS, start=90, end=270),
    (-INNER_X, -INNER_Y),
    s3d.arc(center=(-FILLET_MID_X, -FILLET_MID_X), r=FILLET_RADIUS, start=90, end=0),
    (-LOBE_RADIUS, -LOBE_CENTER_DISTANCE),
    s3d.arc(center=(0, -LOBE_CENTER_DISTANCE), r=LOBE_RADIUS, start=180, end=360),
    (INNER_X, -INNER_Y),
    s3d.arc(center=(FILLET_MID_X, -FILLET_MID_X), r=FILLET_RADIUS, start=180, end=90),
    (LOBE_CENTER_DISTANCE, -LOBE_RADIUS),
    s3d.arc(center=(LOBE_CENTER_DISTANCE, 0), r=LOBE_RADIUS, start=-90, end=90),
    (INNER_X, INNER_Y),
    s3d.arc(center=(FILLET_MID_X, FILLET_MID_X), r=FILLET_RADIUS, start=180, end=270),
    (LOBE_RADIUS, LOBE_CENTER_DISTANCE),
])
plate = s3d.extrude("CrossPlate", outline, PLATE_THICKNESS)
s3d.hole(plate, CENTER_HOLE_RADIUS * 2)
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=s3d.ring(4, LOBE_CENTER_DISTANCE, start=90))