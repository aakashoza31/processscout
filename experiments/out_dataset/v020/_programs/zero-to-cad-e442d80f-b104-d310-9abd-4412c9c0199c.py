import sand3d as s3d

CORE_WIDTH = 80.0
CORE_DEPTH = 50.0
CORE_HEIGHT = 30.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 15.0
RIB_SPACING = 20.0
RIB_LENGTH = 6.0
OVERLAP = 0.2
COOLANT_BORE_DIA = 8.0
BOTTOM_FILLET = 2.0

base = s3d.extrude("Part", s3d.poly([(-CORE_WIDTH / 2, -CORE_DEPTH / 2), (CORE_WIDTH / 2, -CORE_DEPTH / 2), (CORE_WIDTH / 2, CORE_DEPTH / 2 - NOTCH_DEPTH), (CORE_WIDTH / 2 - NOTCH_WIDTH, CORE_DEPTH / 2 - NOTCH_DEPTH), (CORE_WIDTH / 2 - NOTCH_WIDTH, CORE_DEPTH / 2), (-CORE_WIDTH / 2 + NOTCH_WIDTH, CORE_DEPTH / 2), (-CORE_WIDTH / 2 + NOTCH_WIDTH, CORE_DEPTH / 2 - NOTCH_DEPTH), (-CORE_WIDTH / 2, CORE_DEPTH / 2 - NOTCH_DEPTH)]), CORE_HEIGHT)
s3d.hole(base, COOLANT_BORE_DIA)
s3d.at(base, z=RIB_HEIGHT)
ribs_x = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 1, CORE_WIDTH + RIB_LENGTH - 2 * OVERLAP).move(y=-CORE_DEPTH / 2 + RIB_SPACING, z=0))
ribs_x_other = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 1, CORE_WIDTH + RIB_LENGTH - 2 * OVERLAP).move(y=CORE_DEPTH / 2 - RIB_SPACING, z=0))
ribs_y_low = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(2, 1, CORE_WIDTH - 2 * RIB_SPACING).move(y=-CORE_DEPTH / 2 - RIB_LENGTH / 2 + OVERLAP, z=0))
ribs_y_high = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(2, 1, CORE_WIDTH - 2 * RIB_SPACING).move(y=CORE_DEPTH / 2 + RIB_LENGTH / 2 - OVERLAP, z=0))
s3d.join(base, ribs_x, ribs_x_other, ribs_y_low, ribs_y_high)
s3d.fillet(base, BOTTOM_FILLET, edges="bottom")