import sand3d as s3d

LENGTH = 99.99
WIDTH = 40
THICKNESS = 20
END_RADIUS = 20
HOLE_D = 10
NOTCH_D = 4

outline = s3d.poly([(-LENGTH/2, -WIDTH/2), (LENGTH/2-END_RADIUS, -WIDTH/2), s3d.arc(center=(LENGTH/2-END_RADIUS, 0), r=END_RADIUS, start=-90, end=90), (LENGTH/2-END_RADIUS, WIDTH/2), (-LENGTH/2, WIDTH/2)])
body = s3d.extrude("body", outline, THICKNESS)
s3d.hole(body, HOLE_D, on=[(-12, 0)])
s3d.hole(body, NOTCH_D, on=[(-22, -WIDTH/2), (8, -WIDTH/2)])