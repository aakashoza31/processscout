import sand3d as s3d

LENGTH = 155.6
DEPTH = 25.4
HEIGHT = 33.1
TAPER = 35
HOLE_D = 4.5

bar = s3d.extrude("bar", s3d.poly([(-LENGTH/2, 8), (-LENGTH/2+TAPER, 0), (LENGTH/2, 0), (LENGTH/2, HEIGHT), (-LENGTH/2, HEIGHT)]), DEPTH, both=True)
s3d.hole(bar, HOLE_D, on=[(-55, 12), (-5, 16), (40, 19)])
bar = s3d.at(bar, rx=90)
