import sand3d as s3d

LENGTH = 3352.8
DEPTH = 203.2
HEIGHT = 177.8
BEVEL_HEIGHT = 25.4
BEVEL_RUN = 69.85
TOP_FLAT_HALF = 31.75

section = s3d.poly([(-DEPTH / 2, 0), (DEPTH / 2, 0), (DEPTH / 2, HEIGHT - BEVEL_HEIGHT), (TOP_FLAT_HALF, HEIGHT), (-TOP_FLAT_HALF, HEIGHT), (-DEPTH / 2, HEIGHT - BEVEL_HEIGHT)])
bar = s3d.extrude("Beveled rectangular bar", section, LENGTH, on=s3d.Frame(origin=(-LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
