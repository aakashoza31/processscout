import sand3d as s3d

WIDTH = 381.0
LENGTH = 635.0
SLAB_THICKNESS = 38.1
LEG_DEPTH = 95.25
LEG_THICKNESS = 38.1

profile = s3d.poly([(-LENGTH / 2, 0), (LENGTH / 2, 0), (LENGTH / 2, -LEG_DEPTH), (LENGTH / 2 - LEG_THICKNESS, -LEG_DEPTH), (LENGTH / 2 - LEG_THICKNESS, SLAB_THICKNESS), (-LENGTH / 2, SLAB_THICKNESS)])
slab_with_end_leg = s3d.extrude("SlabWithEndLeg", profile, WIDTH, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
s3d.at(slab_with_end_leg, x=-WIDTH / 2, y=0, z=LEG_DEPTH)