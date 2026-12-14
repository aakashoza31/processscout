import sand3d as s3d

HALF_WIDTH = 76.2
HALF_HEIGHT = 15.875
TOP_INSET_X = 63.05
EXTRUSION_DEPTH = 31.75
EXTRUSION_OFFSET = 25.4

profile = s3d.poly([(-HALF_WIDTH, -HALF_HEIGHT), (HALF_WIDTH, -HALF_HEIGHT), (TOP_INSET_X, HALF_HEIGHT), (-TOP_INSET_X, HALF_HEIGHT)])
prism = s3d.extrude("Trapezoidal_prism", profile, EXTRUSION_DEPTH)
s3d.at(prism, z=0)