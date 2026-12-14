import sand3d as s3d

LENGTH = 102.27
WIDTH = 52.57
BASE_DEPTH = 25.4
RAIL_HEIGHT = 29.58
RAIL_DEPTH = 6.35

solid = s3d.extrude("SteppedSolid", s3d.poly([(-LENGTH / 2, 0), (LENGTH / 2, 0), (LENGTH / 2, -RAIL_HEIGHT), (LENGTH / 2 - RAIL_DEPTH, -RAIL_HEIGHT), (LENGTH / 2 - RAIL_DEPTH, -BASE_DEPTH), (-LENGTH / 2, -BASE_DEPTH)]), WIDTH)
solid = s3d.at(solid, y=-WIDTH / 2, rx=-90)