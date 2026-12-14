import sand3d as s3d

WIDTH = 200.4
HEIGHT = 189.4
THICKNESS = 20

outline = s3d.poly([(-100.2, 57), (-60, 82), (-60, 175), (-53, HEIGHT), (91, HEIGHT), (100.2, 180), (100.2, 68), (92, 59), (40, 51), (-39, 0), (-96, 43)], fillet=8)
plate = s3d.extrude("plate", outline, THICKNESS, both=True)
s3d.transform(plate, rx=90)