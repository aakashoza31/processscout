import sand3d as s3d

WIDTH = 80
DEPTH = 39.99
THICKNESS = 10
BEVEL = 0.8

plate = s3d.extrude("plate", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), s3d.arc(center=(0, 0), r=WIDTH / 2, start=0, end=180)]), THICKNESS)
s3d.chamfer(plate, BEVEL, edges="top")