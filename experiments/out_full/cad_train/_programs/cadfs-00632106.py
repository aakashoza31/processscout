import sand3d as s3d

AXIS_X = -6.35
FLOOR_HEIGHT = 9.525
BOTTOM_HEIGHT = 0.0

# Sketch profile points in millimetres: (radius from the revolve axis, height).
profile = [
    (0, BOTTOM_HEIGHT), (39.37, 0), (39.37, 4.00),
    s3d.arc(through=(40.01, 5.68), to=(41.60, 6.52)),
    s3d.arc(through=(54.62, 12.10), to=(62.62, 23.78)),
    s3d.arc(through=(68.99, 45.10), to=(67.77, 45.72)),
    s3d.arc(through=(66.88, 45.43), to=(66.33, 44.68)),
    (59.95, 25.25),
    s3d.arc(through=(51.64, 13.87), to=(38.23, 9.53)),
    (6.35, FLOOR_HEIGHT), (0, FLOOR_HEIGHT),
]
s3d.revolve("Bowl", profile)