import sand3d as s3d

LENGTH = 80
DEPTH = 70
THICKNESS = 10
LEG = 20
BEVEL = 2

profile = s3d.poly([(-LENGTH / 2, -DEPTH / 2), (LENGTH / 2, -DEPTH / 2), (LENGTH / 2, -DEPTH / 2 + LEG), (-LENGTH / 2 + LEG, -DEPTH / 2 + LEG), (-LENGTH / 2 + LEG, DEPTH / 2), (-LENGTH / 2, DEPTH / 2)])
plate = s3d.extrude("L plate", profile, THICKNESS)
s3d.chamfer(plate, BEVEL, edges="top bottom")