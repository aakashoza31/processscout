import sand3d as s3d

OUTER_RADIUS = 279.4
THICKNESS = 25.4
CHAMFER_WIDTH = 5.08
RIM_CUT_CENTER_RADIUS = 278.83
RIM_CUT_CENTER_Z = THICKNESS
RIM_CUT_RADIUS = 13.34
HOLE_RADIUS = 76.38

plate = s3d.revolve("Plate", [(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, THICKNESS - CHAMFER_WIDTH), (OUTER_RADIUS - CHAMFER_WIDTH, THICKNESS), (0, THICKNESS)])
# Measured through-hole centres in plate coordinates, rounded to 0.01 mm.
HOLE_CENTERS = [(-138.29, -41.86), (105.40, -98.83), (32.89, 140.69)]
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTERS)
rim_cutter = s3d.torus("RimCut", 2 * RIM_CUT_CENTER_RADIUS, 2 * RIM_CUT_RADIUS)
rim_cutter = s3d.at(rim_cutter, z=RIM_CUT_CENTER_Z - RIM_CUT_RADIUS)
s3d.cut(plate, rim_cutter)