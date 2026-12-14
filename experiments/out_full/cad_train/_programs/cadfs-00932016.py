import sand3d as s3d

HALF_SIDE = 15240
SIDE = 2 * HALF_SIDE
SLAB_THICKNESS = 25.4

plate = s3d.box("Plate", SIDE, SIDE, SLAB_THICKNESS)
