import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 50.0
HOUSING_HEIGHT = 20.0
WALL_THICKNESS = 2.0
LATCH_WIDTH = 20.0
LATCH_THICKNESS = 5.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 30.0
POCKET_HEIGHT = 8.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_MARGIN = 5.0
SNAP_NOTCH_WIDTH = 5.0
SNAP_NOTCH_DEPTH = 2.0
EDGE_CHAMFER = 0.5

outer_profile = s3d.poly([(-40,-27.5),(40,-27.5),(40,22.5),(40,27.5),(10,27.5),(10,22.5),(-10,22.5),(-10,27.5),(-40,27.5),(-40,22.5)])
outer = s3d.extrude("OuterHousing", outer_profile, HOUSING_HEIGHT)
inner_profile = s3d.poly([(-38,-25.5),(38,-25.5),(38,20.5),(8,20.5),(8,25.5),(-8,25.5),(-8,20.5),(-38,20.5)])
inner = s3d.at(s3d.extrude("InnerCavity", inner_profile, HOUSING_HEIGHT + 2*WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(outer, inner)
pocket = s3d.at(s3d.box("PocketCutter", POCKET_WIDTH, POCKET_DEPTH + WALL_THICKNESS, POCKET_HEIGHT), y=-12.5, z=6.0)
s3d.cut(outer, pocket)
s3d.chamfer(outer, EDGE_CHAMFER, angle=60)