import sand3d as s3d

WIDTH = 12.5
DEPTH = 20
HEIGHT = 5

result = s3d.extrude("result", s3d.poly([(-6.25, -5), (1.25, -5), (1.25, -10), (6.25, -10), (6.25, 10), (1.25, 10), (1.25, 5), (-6.25, 5)]), HEIGHT)