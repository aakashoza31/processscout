import sand3d as s3d

WIDTH = 300.0
LENGTH = 400.0
THICKNESS = 20.0
OFFSET = 25.0

plate = s3d.extrude("RoundedPlate", s3d.poly([s3d.arc(center=(0, -LENGTH / 2 + WIDTH / 2), r=WIDTH / 2, start=180, end=360), (WIDTH / 2, LENGTH / 2), (-WIDTH / 2, LENGTH / 2)]), THICKNESS)