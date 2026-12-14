import sand3d as s3d

DEPTH = 50.8

# Sketch outline coordinates in millimetres, retained from the source drawing.
OUTLINE_POINTS = [
    (-67.42, 69.49),
    (-88.78, -76.29),
    (-26.74, -6.11),
    (-27.08, -6.11),
    (26.83, -67.48),
    (56.33, 0.00),
    (45.14, 86.11),
    (0.00, 15.59),
    (-12.16, 44.07),
]
outline = s3d.poly(OUTLINE_POINTS)
sketch = s3d.extrude("Extruded sketch", outline, DEPTH)