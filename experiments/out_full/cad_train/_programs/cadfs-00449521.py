import sand3d as s3d

LENGTH = 1270
THICKNESS = 19.05
HEIGHT = 254

profile = s3d.poly([(-LENGTH/2, 0), (-LENGTH/2 + 75, 0), (-LENGTH/2 + 235, HEIGHT - 85), (LENGTH/2 - 235, HEIGHT - 85), (LENGTH/2 - 75, 0), (LENGTH/2, 0), (LENGTH/2 - 160, HEIGHT), (-LENGTH/2 + 160, HEIGHT)])
part = s3d.extrude("part", profile, THICKNESS)
part = s3d.transform(part, rx=90)
