import sand3d as s3d

BASE_DIAMETER = 80.0
GEAR_THICKNESS = 12.0
NUM_TEETH = 24
TOOTH_WIDTH = 5.0
TOOTH_DEPTH = 6.0
BORE_DIAMETER = 20.0
SNAP_GROOVE_WIDTH = 3.0
SNAP_GROOVE_DEPTH = 2.0
ROOT_RELIEF_RADIUS = 2.0
EDGE_CHAMFER = 0.8

body = s3d.cylinder("Gear", BASE_DIAMETER, GEAR_THICKNESS)
s3d.hole(body, BORE_DIAMETER)
s3d.pocket(body, s3d.circle(BORE_DIAMETER + SNAP_GROOVE_WIDTH), depth=SNAP_GROOVE_DEPTH, on=body.face("top").offset(-GEAR_THICKNESS / 2 + SNAP_GROOVE_DEPTH / 2))
tooth_radius = BASE_DIAMETER / 2 - TOOTH_DEPTH / 2
root_relief_offset = -TOOTH_DEPTH / 2 + ROOT_RELIEF_RADIUS
profile = s3d.poly([(-TOOTH_WIDTH / 2, -TOOTH_DEPTH / 2), (TOOTH_WIDTH / 2, -TOOTH_DEPTH / 2), (TOOTH_WIDTH / 2, TOOTH_DEPTH / 2), (-TOOTH_WIDTH / 2, TOOTH_DEPTH / 2)])
tool = s3d.extrude("tooth cut", profile, GEAR_THICKNESS + 2.0)
tool = s3d.join(tool, s3d.at(s3d.cylinder("relief cut", ROOT_RELIEF_RADIUS * 2, GEAR_THICKNESS + 2.0), x=root_relief_offset))
tool = s3d.at(tool, z=-1)
s3d.cut(body, s3d.at(tool, on=s3d.ring(NUM_TEETH, tooth_radius)))
s3d.chamfer(body, EDGE_CHAMFER, angle=45)
