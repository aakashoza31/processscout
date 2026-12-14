import sand3d as s3d

OUTER_DIAMETER = 80.0
BORE_DIAMETER = 40.0
GEAR_THICKNESS = 15.0
NUM_TEETH = 20
TOOTH_THICKNESS = 4.0
TOOTH_DEPTH = 6.0
KEY_WIDTH = 6.0
KEY_DEPTH = 8.0
CHAMFER = 0.5

ring = s3d.cylinder("Ring", OUTER_DIAMETER, GEAR_THICKNESS)
s3d.hole(ring, BORE_DIAMETER)
tooth_cutter = s3d.box("tooth cutter", TOOTH_THICKNESS, TOOTH_DEPTH, GEAR_THICKNESS + 2.0)
tooth_cutter = s3d.at(tooth_cutter, y=BORE_DIAMETER / 2 + TOOTH_DEPTH / 2, z=-1.0)
s3d.cut(ring, s3d.at(tooth_cutter, on=s3d.ring(NUM_TEETH, 0)))